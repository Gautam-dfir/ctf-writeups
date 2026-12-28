#!/usr/bin/env python3

# Local RSA demonstration
p = 61
q = 53

n = p * q
e = 17
d = pow(e, -1, (p - 1) * (q - 1))

message = 42
c = pow(message, e, n)


def parity_oracle(ciphertext):
    plaintext = pow(ciphertext, d, n)
    return plaintext & 1


print("[+] RSA modulus:", n)
print("[+] Ciphertext:", c)
print("[+] Original parity:", parity_oracle(c))

modified_c = (c * pow(2, e, n)) % n

print("[+] Modified ciphertext:", modified_c)
print("[+] Modified parity:", parity_oracle(modified_c))

if parity_oracle(modified_c) == 0:
    print("[+] Message is in the lower half of the RSA range")
else:
    print("[+] Message is in the upper half of the RSA range")
