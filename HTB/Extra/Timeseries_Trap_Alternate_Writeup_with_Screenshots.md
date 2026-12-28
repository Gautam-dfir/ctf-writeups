# Timeseries Trap — Alternate Write-Up
## Aqualis Water Treatment / AQL-CORE-9 Exfiltration — Field Analyst Notes

**Flag:** `CTF{7h3_cl0ck_wh1sp3rs_232bf4fc}`

---

## 0. TL;DR (Analyst's conclusion, one paragraph)

Someone with gateway access (operator `j.rivera`, per the SSH session in `gateway.log`)
abused a "link-encoder" feature to hide the AQL-CORE-9 recipe inside otherwise-normal
sensor telemetry. The data never touched an unusual protocol, port, or destination —
it rode inside the *arrival timing* of ordinary UDP/5510 packets from transmitter
FT-107. Two deliberate micro-delays (~20 ms = bit 0, ~60 ms = bit 1) encode a
187-byte framed blob (`TRP1` magic), AES-128-CTR encrypted with a key built from the
first 16 sensors' calibration bytes **in gateway registration order**, zlib-compressed
inside. CRC32 over the frame validates the decode before any crypto is attempted.

---

## 1. Why timing, and not content

The first analytical decision: **what to look at.** A recipe exfiltration normally
suggests hunting uploads, DNS TXT records, SMTP, or print jobs. Nothing in the logs
points to any egress channel — the only "egress" is the telemetry mirror on UDP/5510.

`sensors.yaml` is the pivot. It declares:

- `nominal_interval_ms: 500`
- `jitter_tolerance_ms: ±15`

That tolerance line is the case in miniature: **the plant itself promises that
delivery timing is meaningful to ±15 ms.** Any transmitter whose packets arrive
*systematically late* is either broken — or talking. Sensor *values* can look
perfectly healthy while the *schedule* is the signal. The recovered JSON even says
it outright: *"The schedule was never just a schedule."*

Working hypothesis after Step 1: **covert timing channel on UDP/5510.**

## 2. Reading the gateway log like a confession

`gateway.log` is not just a hint source — read in order, it narrates the attack:

| Log signal | What it hands you |
|---|---|
| `link-encoder initialized` | A timing-modulation mechanism exists on the link scheduler. Confirms the hypothesis. |
| `registered sensor ...` (×16 first) | The **ordering rule** for key material. Registration order ≠ alphabetical. Sorting IDs alphabetically produces a wrong key — this is the challenge's main trap. |
| `link-encoder seeded with 16 calibration bytes` | Key length = 16 bytes = AES-128, and the source = per-sensor `cal` bytes in `sensors.yaml`. |
| Rivera's SSH session | Attribution + confirms the encoder was configured interactively, not by accident. |
| `telemetry mirror started on UDP/5510` | Exactly which stream to mine in `telemetry.pcap`. |

The first 16 registered sensors:

```
PT-109, LT-116, LT-113, FT-108, FT-105, FT-115, PT-110, FT-113,
TT-108, TT-111, PT-113, LT-103, FT-111, PT-105, TT-101, TT-107
```

Concatenating their `cal` bytes **in this exact order** yields:

```
Key (hex): f05d9b66d1877dffb5d46f9ea92669ef
```

## 3. Quantifying the anomaly: delay, per transmitter

Each UDP/5510 JSON payload carries the sensor's own `ts`. The PCAP supplies ground
truth capture time. Define:

```
delay_ms = (pcap_capture_ts − payload.ts) × 1000
```

Healthy transmitters: delay hugs ~0 ms (capture jitter only).
Compromised pattern: delay is *quantized into two elevated bands* instead of being
noise — the signature of on/off keying rather than congestion.

Group by sensor ID. FT-107 stands out: a **continuous** anomalous window, sequence
numbers **4405 → 5900**, delays cleanly bimodal around ~20 ms and ~60 ms. Other
transmitters show elevated delays too, but fragmented — FT-107 is the one with a
sustained, decodable run.

```
run length = 5900 − 4405 + 1 = 1496 bits = 187 bytes   ← exactly byte-aligned

![FT-107 inter-packet delay and encoded window](SC3_ft107_window.png)
```

## 4. Demodulation

![Wireshark UDP stream showing telemetry timing data](Screenshot_2026-09-09_19-20-57.png)

- Threshold at the band midpoint: **40 ms**.
- `delay < 40 ms → 0`, `delay > 40 ms → 1`.
- Pack **MSB-first**.

Self-check that costs nothing: the first four bytes demodulate to ASCII `54 52 50 31`
= **`TRP1`**. Random timing noise cannot produce a magic value, so the threshold,
sequence window, and bit order are all confirmed before touching crypto.

## 5. Frame anatomy (187 bytes)

```
 0   4      Magic    "TRP1"
 4   1      Version  0x01
 5   1      Flags    0x00
 6   2      Ciphertext length  0x009f = 159  (big-endian)
 8   16     CTR IV   4b6cd21db2d5ee3f47a7c7a9b066a6da
24   159    Ciphertext (encrypted zlib stream)
183  4      CRC32 trailer = 3df998ba
```

**CRC32 over bytes [0:183] == 3df998ba** — an independent, crypto-free integrity
proof over the whole timing reconstruction. If the threshold or sequence range were
off by one bit, this check fails. It doesn't.

## 6. Recovery chain

![Terminal output showing TRP1 frame validation and recovered JSON](Screenshot_2026-09-09_19-27-39.png)

```
159-byte ciphertext
  → AES-128-CTR (key f05d9b66d1877dffb5d46f9ea92669ef, IV from frame)
  → plaintext begins 78 da  ⇒ zlib stream
  → decompress → JSON
```

Recovered message:

```json
{
  "to": "ops",
  "from": "j.rivera",
  "subject": "AQL-CORE-9",
  "msg": "If you can read this, you heard the whisper. The schedule was never just a schedule.",
  "flag": "CTF{7h3_cl0ck_wh1sp3rs_232bf4fc}"
}
```

## 7. Failure modes worth documenting

1. **Alphabetical key ordering** — the designed trap. Only registration order works.
2. **Choosing the wrong sensor** — several transmitters look noisy; only FT-107's
   run is continuous and 1496-bit aligned.
3. **Threshold placement** — any cutoff between the ~20/~60 ms bands works; 40 ms
   midpoint is the robust choice.
4. **Bit packing order** — LSB-first yields garbage; TRP1 magic instantly reveals
   MSB-first is correct.

## 8. Final answer

- **Channel:** covert packet-timing modulation inside legitimate UDP/5510 telemetry
- **Modulation:** 2-band inter-packet delay, ~20 ms / ~60 ms, threshold 40 ms, MSB-first
- **Frame:** TRP1 v1, 187 bytes, CRC32-validated
- **Crypto:** AES-128-CTR, key from first 16 registered sensors' cal bytes, zlib payload
- **Attribution:** operator j.rivera (SSH session on gateway)
- **Flag:** `CTF{7h3_cl0ck_wh1sp3rs_232bf4fc}`
