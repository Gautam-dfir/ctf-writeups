# Faulty Archive (Forensics/Crypto, 289 solves)  —  TUCTF{W@tch_Out_f0r_Th3_Backup}

Files: public.pem (n,e), flag.enc (decimal RSA ciphertext c), portal.log, archive.b64

The purge was incomplete: portal.log's [DEBUG] payload is base64 of a SECOND RSA
public key (n2,e). The flag's modulus n1 (public.pem) and n2 share a common prime.

Shared-factor attack:
  p = gcd(n1, n2)        # 512-bit common prime
  q = n1 // p
  d = inverse(65537, (p-1)(q-1))
  m = pow(c, d, n1)  ->  TUCTF{W@tch_Out_f0r_Th3_Backup}

Lesson: reusing a prime across keys (bad RNG / backup) lets gcd factor both.
