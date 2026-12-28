#!/usr/bin/env python3
"""Boxy Proxy: rebuild the CA key from its factored modulus, forge a client certificate,
and complete the custom handshake to read the encrypted flag message.

Usage:
  python3 solve_boxy_proxy.py ca_cert.pem --listen 9999        # tunnel must forward to this port
  python3 solve_boxy_proxy.py ca_cert.pem --p P --q Q --listen 9999   # if FactorDB is unavailable

Register the tunnel first (see writeup): POST /register-proxy with the tunnel host and port.
"""
import argparse
import json
import secrets
import socket
import struct
import urllib.request
from datetime import datetime, timedelta, timezone

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa, x25519
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.x509.oid import NameOID

SALT_LENGTH = padding.PSS.MAX_LENGTH  # assumed; the server accepts RSA-PSS with max salt


def factor_modulus(n):
    """Look up the CA modulus on FactorDB. Returns (p, q) for a fully factored key."""
    with urllib.request.urlopen(f"https://factordb.com/api?query={n}", timeout=20) as resp:
        info = json.loads(resp.read().decode())
    factors = [int(f) for f, _ in info.get("factors", [])]
    if len(factors) != 2 or info.get("status") not in ("FF", "P"):
        raise SystemExit(f"FactorDB status {info.get('status')}: no complete factorisation")
    return factors[0], factors[1]


def rebuild_ca_key(p, q, e, n):
    """Derive d, the CRT parameters, and the full RSA private key from p and q."""
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    numbers = rsa.RSAPrivateNumbers(
        p=p, q=q, d=d,
        dmp1=d % (p - 1), dmq1=d % (q - 1), iqmp=pow(q, -1, p),
        public_numbers=rsa.RSAPublicNumbers(e, n),
    )
    return numbers.private_key()


def issue_client_cert(ca_key, ca_cert, client_pub):
    """Client certificate with subject 'proxy-node', issued and signed by the CA key."""
    now = datetime.now(timezone.utc)
    cert = (
        x509.CertificateBuilder()
        .subject_name(x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "proxy-node")]))
        .issuer_name(ca_cert.subject)
        .public_key(client_pub)
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - timedelta(minutes=5))
        .not_valid_after(now + timedelta(days=1))
        .sign(ca_key, hashes.SHA256())
    )
    return cert.public_bytes(serialization.Encoding.PEM)


def pss():
    return padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=SALT_LENGTH)


def recv_exact(sock, n):
    buf = b""
    while len(buf) < n:
        chunk = sock.recv(n - len(buf))
        if not chunk:
            raise EOFError("connection closed")
        buf += chunk
    return buf


def recv_msg(sock):
    (length,) = struct.unpack(">I", recv_exact(sock, 4))
    return recv_exact(sock, length)


def send_msg(sock, body):
    sock.sendall(struct.pack(">I", len(body)) + body)


def handshake(sock, ca_key, ca_cert):
    """Run the client side of the protocol and return the decrypted message."""
    # Server: prefix line, greeting, RSA key, X25519 key, PSS signature of the X25519 key.
    while sock.recv(1) != b"\n":  # the prefix line (IP:port) is not needed
        pass
    recv_msg(sock)                                   # greeting
    server_rsa = serialization.load_pem_public_key(recv_msg(sock))
    server_x = recv_msg(sock)
    server_sig = recv_msg(sock)
    server_rsa.verify(server_sig, server_x, pss(), hashes.SHA256())

    # Client: CA-signed certificate, our X25519 key, and PSS signature of that key.
    client_rsa = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    cert_pem = issue_client_cert(ca_key, ca_cert, client_rsa.public_key())
    x_priv = x25519.X25519PrivateKey.generate()
    x_pub = x_priv.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    send_msg(sock, cert_pem)
    send_msg(sock, x_pub)
    send_msg(sock, client_rsa.sign(x_pub, pss(), hashes.SHA256()))

    # Both sides: X25519 secret -> HKDF-SHA256 -> AES-256-GCM key.
    shared = x_priv.exchange(x25519.X25519PublicKey.from_public_bytes(server_x))
    key = HKDF(algorithm=hashes.SHA256(), length=32, salt=None, info=b"handshake encryption").derive(shared)
    message = recv_msg(sock)                         # nonce (12) | ciphertext | tag
    return AESGCM(key).decrypt(message[:12], message[12:], None)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("ca_cert", help="ca_cert.pem")
    parser.add_argument("--p", type=int)
    parser.add_argument("--q", type=int)
    parser.add_argument("--listen", type=int, default=9999)
    args = parser.parse_args()

    with open(args.ca_cert, "rb") as fh:
        ca_cert = x509.load_pem_x509_certificate(fh.read())
    pub = ca_cert.public_key().public_numbers()
    p, q = (args.p, args.q) if args.p and args.q else factor_modulus(pub.n)
    if p * q != pub.n:
        raise SystemExit("p * q does not equal the CA modulus")
    ca_key = rebuild_ca_key(p, q, pub.e, pub.n)

    server = socket.create_server(("0.0.0.0", args.listen))
    print(f"[*] waiting for the proxy to connect on port {args.listen}")
    conn, addr = server.accept()
    with conn:
        flag_message = handshake(conn, ca_key, ca_cert)
    print(flag_message.decode(errors="replace"))


if __name__ == "__main__":
    main()
