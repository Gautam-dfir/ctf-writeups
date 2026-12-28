#!/usr/bin/env python3
"""
Vaultify - SHA256 Length Extension Attack (Werkzeug compatible)
"""

import struct
import urllib.parse
import socket
import sys

HOST = "2.29.10.21"
PORT = 5000

ORIG_MSG = b"user=guest&action=view&role=user"
ORIG_MAC = "ae68dbfc5b5473c14f39ec67ce049770104978eaf9c36e95375a7780eb0226b8"
APPEND   = b"&role=admin"

def sha256_padding(length: int) -> bytes:
    pad = b"\x80"
    pad += b"\x00" * ((56 - (length + 1) % 64) % 64)
    pad += struct.pack(">Q", length * 8)
    return pad

def process_block(state, block):
    K = [
        0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
        0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
        0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
        0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
        0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
        0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
        0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
        0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2
    ]
    def rotr(x, n): return ((x >> n) | (x << (32 - n))) & 0xffffffff
    def ch(x, y, z): return (x & y) ^ (~x & z)
    def maj(x, y, z): return (x & y) ^ (x & z) ^ (y & z)
    def s0(x): return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)
    def s1(x): return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)
    def g0(x): return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)
    def g1(x): return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)

    w = list(struct.unpack(">16I", block))
    for i in range(16, 64):
        w.append((g1(w[i-2]) + w[i-7] + g0(w[i-15]) + w[i-16]) & 0xffffffff)

    a, b, c, d, e, f, g, h = state
    for i in range(64):
        t1 = (h + s1(e) + ch(e, f, g) + K[i] + w[i]) & 0xffffffff
        t2 = (s0(a) + maj(a, b, c)) & 0xffffffff
        h, g, f, e, d, c, b, a = g, f, e, (d + t1) & 0xffffffff, c, b, a, (t1 + t2) & 0xffffffff

    return [(state[i] + x) & 0xffffffff for i, x in enumerate([a, b, c, d, e, f, g, h])]

def length_extension(mac_hex, msg, append, secret_len):
    state = [int(mac_hex[i:i+8], 16) for i in range(0, 64, 8)]
    total_len = secret_len + len(msg)
    glue = sha256_padding(total_len)

    new_len = total_len + len(glue) + len(append)
    final_pad = b"\x80"
    final_pad += b"\x00" * ((56 - (len(append) + 1) % 64) % 64)
    final_pad += struct.pack(">Q", new_len * 8)

    data = append + final_pad
    for i in range(0, len(data), 64):
        state = process_block(state, data[i:i+64])

    new_mac = "".join(f"{x:08x}" for x in state)
    forged = msg + glue + append
    return new_mac, forged

def send(path):
    req = (
        f"GET {path} HTTP/1.1\r\n"
        f"Host: {HOST}:{PORT}\r\n"
        f"Connection: close\r\n"
        f"\r\n"
    ).encode()
    with socket.create_connection((HOST, PORT), timeout=6) as sock:
        sock.sendall(req)
        resp = b""
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                break
            resp += chunk
    return resp.decode(errors="replace")

def main():
    print("[*] Testing original token first...")
    orig_path = f"/api/command?message={urllib.parse.quote(ORIG_MSG.decode())}&mac={ORIG_MAC}"
    print(send(orig_path).split("\r\n\r\n")[-1])
    print()

    # Main attack - secret_len = 16 (as advertised)
    print("[*] Running length extension (secret_len=16)...")
    new_mac, forged = length_extension(ORIG_MAC, ORIG_MSG, APPEND, 16)

    print(f"[+] New MAC     : {new_mac}")
    print(f"[+] Forged msg  : {forged.hex()}")
    print(f"[+] Forged len  : {len(forged)}")

    encoded = urllib.parse.quote_from_bytes(forged)
    path = f"/api/command?message={encoded}&mac={new_mac}"

    print("\n[*] Sending forged request...")
    resp = send(path)
    print(resp)

    if "bad MAC" not in resp and "403" not in resp:
        print("\n[+++] SUCCESS - Flag should be above")
    else:
        print("\n[-] Still bad MAC. Server is probably truncating at null bytes.")

if __name__ == "__main__":
    main()