# PicoCTF — Wireshark doo dooo do doo... 🦈

| Field       | Details                        |
|-------------|--------------------------------|
| **Category**    | Forensics                  |
| **Difficulty**  | Medium                     |
| **File**        | `shark1.pcapng`            |
| **Flag**        | `picoCTF{p33kab00_1_s33_u_deadbeef}` |

---

## Challenge Description

> Can you find the flag?  
> [shark1.pcapng](shark1.pcapng)

---

## Overview

This is a network forensics challenge. We are given a `.pcapng` packet capture file. The goal is to dig through HTTP traffic, find a suspicious response, and decode the hidden flag — which turns out to be ROT13-encoded.

---

## Step 1 — Open the Challenge

The challenge is hosted on **CyLab Security Academy** (picoCTF). After opening the challenge card, we download `shark1.pcapng` and open it in Wireshark.

![Challenge card on CyLab Security Academy](Screenshot_2026-05-15_14_58_04.png)

*The challenge is rated Medium  — a solid intro to pcap analysis.*

---

## Step 2 — Filter HTTP Traffic

The raw capture contains **987 packets** across many protocols. To narrow things down, apply the `http` display filter in Wireshark's filter bar:

```
http
```

This cuts the view down to **288 packets (29.2%)** — only HTTP traffic.

![Wireshark with http filter showing packet list](Screenshot_2026-05-15_15_07_08.png)

Scanning the filtered list, **packet 827** immediately stands out:

- **Source:** `18.222.37.134` (external IP — not part of the local `192.168.38.x` subnet)
- **Method:** `GET / HTTP/1.1`
- **Response:** `HTTP/1.1 200 OK (text/html)`
- **Length:** Only **384 bytes** — suspiciously small for a webpage

The hex dump at the bottom already hints at content worth investigating: `Gur synt vf cvpbPGS{...}` is partially visible.

---

## Step 3 — Examine Packet 827 in Detail

Clicking packet 827 and expanding the detail pane confirms this is an HTTP response from an Apache/2.4.29 server. The `Content-Length: 47` field is the tell — only 47 bytes of actual HTML body content.

![Wireshark packet list with packet 827 selected](Screenshot_2026-05-15_15_07_37.png)

The hex dump on the right side confirms the body ends with something that looks like a flag format — but it's been obfuscated.

---

## Step 4 — Follow the HTTP Stream

Right-click on packet 827 → **Follow → HTTP Stream** (Stream 5).

This reconstructs the full HTTP conversation:

**Request (red):**
```
GET / HTTP/1.1
Host: 18.222.37.134
Connection: keep-alive
...
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) ...
```

**Response (blue):**
```
HTTP/1.1 200 OK
Date: Mon, 10 Aug 2020 01:51:45 GMT
Server: Apache/2.4.29 (Ubuntu)
Last-Modified: Fri, 07 Aug 2020 00:45:02 GMT
Content-Length: 47
Content-Type: text/html

Gur synt vf cvpbPGS{c33xno00_1_f33_h_qrnqorrs}
```

![Wireshark Follow HTTP Stream dialog showing encoded flag](Screenshot_2026-05-15_15_07_53.png)

The entire response body is a single line:

```
Gur synt vf cvpbPGS{c33xno00_1_f33_h_qrnqorrs}
```

This is the encoded flag.

---

## Step 5 — Identify the Cipher

The string `Gur synt vf` is the classic giveaway for **ROT13** — a simple substitution cipher that shifts each letter by 13 positions. Decoded:

| Encoded | Decoded |
|---------|---------|
| `Gur`   | `The`   |
| `synt`  | `flag`  |
| `vf`    | `is`    |

So the full plaintext will be: *"The flag is picoCTF{...}"*

---

## Step 6 — Decode with ROT13

In the terminal, pipe the encoded string through `rot13`:

```bash
echo "cvpbPGS{c33xno00_1_f33_h_qrnqorrs}" | rot13
```

Output:

```
picoCTF{p33kab00_1_s33_u_deadbeef}
```

![Terminal showing ROT13 decode command and flag output](Screenshot_2026-05-15_15_09_04.png)

---

## Flag

```
picoCTF{p33kab00_1_s33_u_deadbeef}
```

---

## Summary

| Step | Action | Tool |
|------|--------|------|
| 1 | Open pcap file | Wireshark |
| 2 | Filter to HTTP traffic only | Wireshark (`http` filter) |
| 3 | Identify suspicious small response on packet 827 | Wireshark |
| 4 | Follow HTTP Stream to extract response body | Wireshark |
| 5 | Recognise ROT13 encoding from `Gur synt vf` pattern | — |
| 6 | Decode flag | `rot13` (bash) |

---

## Key Takeaways

- **Always filter by protocol** when analysing large pcaps — `http`, `dns`, `ftp` etc. drastically reduce noise.
- **Small responses are suspicious.** A `Content-Length: 47` HTML response in a sea of larger packets is worth clicking on.
- **ROT13 is immediately recognisable.** The trigraph `Gur` at the start of a sentence is the most common indicator.
- **Follow HTTP Stream** is one of Wireshark's most powerful features — it reconstructs the full conversation cleanly, stripping away TCP-layer noise.

---

*Written as part of a picoCTF forensics challenge walkthrough.*
