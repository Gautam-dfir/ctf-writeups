#!/usr/bin/env python3

n = 132893539146357378801671495648304896714783374686234606896606567174271044994782636268523866535571720033125815166521936181355811967088258477218586010488255492307255595954257996118514048266528556438914642887440902241308895492921148056075806705293867460430979307934972093102291811864420138082670741424219899707327

e = 65537

c = 88123211713817998716649026023712693123198053763467668993676256463958755641183075348012808560184490265343053854284321146878536387048801428137520101067487221107245159516496740626700574015878760143152065830735096897862975005805498169912551131111137378404224044822672618378334107563477835821616377538882886507

k = 128


def verify_message(m):
    return 0 <= m < n and pow(m, e, n) == c


def decode_message(m):
    plaintext = m.to_bytes(k, "big")
    print("[+] Hex:", plaintext.hex())
    print("[+] Text:", plaintext.lstrip(b"\x00").decode(
        errors="replace"
    ))


print("[+] RSA Challenge")
print("[+] Modulus bits:", n.bit_length())
print("[+] Public exponent:", e)
print("[+] Block size:", k)

while True:
    candidate = input("\nEnter candidate message (or exit): ")

    if candidate.lower() == "exit":
        break

    try:
        m = int(candidate, 0)
    except ValueError:
        m = int.from_bytes(candidate.encode(), "big")

    print("[+] Candidate integer:", m)

    if verify_message(m):
        print("[+] Correct message found!")
        decode_message(m)
        break
    else:
        print("[-] Incorrect message")