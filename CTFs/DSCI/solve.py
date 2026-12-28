ct = bytes.fromhex("0d4351030a025a065b6b1f03035504462e02190644400c")
k = b"n774qv"
print(bytes(c ^ k[i % len(k)] for i, c in enumerate(ct)))   # b'ctf7{t41l_numb3r_tw1st}'
