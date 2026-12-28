# Incident Report: ICMP-Based Data Exfiltration

## Summary
Workstation **192.168.1.105** used ICMP Echo Request/Reply traffic to **203.0.113.88** as a covert channel to smuggle data out of the network, hidden among normal-looking ping traffic.

## How it was found
- The pcap (`icmp_capture.pcap`) contains 5,000 ICMP packets. The vast majority carry the standard Windows `ping` payload (`abcdefghijklmnopqrstuvwabcdefghi...`), which is normal and expected.
- Filtering ICMP Echo Requests from `192.168.1.105` to `203.0.113.88` and looking for payloads that *deviate* from the default ping pattern turned up **13 packets** (ICMP sequence numbers 101, 106, 111, ... 161, each spaced 5 apart) whose payload starts with the marker `DAT:` followed by a hex string — not part of any legitimate ping payload.
- The firewall log shows these pings as unremarkable `[ICMP ECHO ALLOW]` entries — nothing in the log itself flags them, since content inspection of ICMP payloads isn't typically performed by a standard firewall. This is exactly why ICMP tunneling is an effective exfiltration technique: it rides over a protocol that's rarely deep-inspected.

## Recovering the payload
Concatenating the hex strings from the 13 `DAT:` packets, in sequence-number order, and decoding from hex yields **206 bytes** of binary data. This has been saved for you as:
- `exfiltrated_data.bin` – raw recovered bytes
- `exfiltrated_data.hex` – the same data as a hex string

## Decryption status
I analyzed the recovered 206-byte blob and could **not decrypt it**:
- Its Shannon entropy is ~6.96 bits/byte (out of a max of 8) — consistent with encrypted or compressed data, not plaintext.
- It has no recognizable file signature (not a ZIP/PDF/PNG/GZIP header, etc.).
- Brute-forcing single-byte XOR across all 256 keys produced no readable output.
- I checked the firewall log and other packet fields (TTL, IP ID, ICMP ID) for any embedded key, IV, or passphrase — none were present in the files you provided.

**Conclusion:** the attacker encrypted the stolen data client-side before tunneling it out over ICMP, and the key/IV is not present anywhere in `icmp_capture.pcap` or `firewall.log`. To go further, you'd need the encryption key (e.g., from the compromised host's memory, malware binary/config, or another log source) — with just these two files, the ciphertext has been fully recovered but cannot be decrypted.

## Indicators of Compromise (IOCs)
| Indicator | Value |
|---|---|
| Compromised host | 192.168.1.105 |
| Exfil destination | 203.0.113.88 |
| ICMP ID used | 4919 |
| Covert marker | `DAT:` prefix in ICMP payload |
| Exfil ICMP sequence numbers | 101, 106, 111, 116, 121, 126, 131, 136, 141, 146, 151, 156, 161 |
| Recovered ciphertext size | 206 bytes |

## Recommendations
- Isolate 192.168.1.105 and check it for malware/persistence.
- Block/alert on ICMP to 203.0.113.88.
- Deploy ICMP payload inspection (many EDR/NGFW products can flag echo payloads that don't match the OS-standard ping pattern, or fixed ICMP IDs reused across many destinations).
- Hunt for the encryption key locally on the host (process memory, scheduled tasks, dropped files) if attribution/decryption is required.
