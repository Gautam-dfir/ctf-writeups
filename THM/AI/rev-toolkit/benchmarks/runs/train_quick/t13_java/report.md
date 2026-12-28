# Reverse engineering report: `t13_java.jar`

> Generated offline by rev-toolkit (deterministic, no AI/network components). All findings below are derived from tool output recorded in `commands.log`; candidates are NOT verified unless stated.

## 1. Classification

| Property | Value |
|---|---|
| File | Java archive data (JAR) Java archive data (JAR) |
| Format | jar |
| Size | 1170 |
| SHA-256 | dcc2f5c2c2a20661e1f3f083591b4071e622a5295ac46e2c043a0dd46445e6e0 |
| MD5 | aea7be24c1366271dcad26263cc1ac89 |
| Architecture | jvm -bit  |
| Entry point | - |
| main() | - |
| Language/compiler | java |
| Entropy | 7.1471 |
| Suspected category | encoding |
| Analysis time | 1.11 s (quick mode) |

## 2. Flag candidates

| Confidence | Verification | Value | Source | Method | Offset/VA | Transforms |
|---|---|---|---|---|---|---|
| medium | unverified | `flag{j4v4_x0r_idx!!}` | sources/p000/Check.java:checkPassword:L7 | transformation search | - / - | xor index (i*3+0x0) |

_Potential flags are hypotheses. Verify by running the binary (sandbox) or by replaying the reconstructed algorithm. Never submit automatically._

## 3. Suspected techniques (rule-based)

| Technique | Category | Score | Confidence | Evidence |
|---|---|---|---|---|
| Position-dependent transformation (i-based xor/add) | encoding | 4.0 | low | signal transform_index=True |
| Java / Android bytecode | platform | 3.0 | medium | format jar |

## 4. Important functions

| # | Function | Address | Score | Why |
|---|---|---|---|---|
| 1 | `Check.main` | 0x14 | 30.2 | success message (1x); failure message (1x); password/secret (1x); bit/char arithmetic (1x) |
| 2 | `Check.checkPassword` | 0x7 | 9.83 | bit/char arithmetic (2x); check/verify routine (1x); int array literal (20 values) |

Decompiled output: 1 file(s) in `decompiled/` – e.g. `jadx`

## 5. Interesting strings

| Offset | VA | Section | String | Referenced by |
|---|---|---|---|---|
| 0x0 | - | sources/p000/Check.java | `Enter password: ` | - |
| 0x0 | - | sources/p000/Check.java | `Access granted` | - |
| 0x0 | - | sources/p000/Check.java | `Access denied` | - |

## 6. Relevant constants (with origin)

- `sources/p000/Check.java:checkPassword:L7` (bytes, 20 bytes, VA -): `666f676e776526632c4466115678434948121744`

## 7. Binary structure & protections


## 8. Hypotheses

- **position-dependent** (low): Position-dependent transformation (i-based xor/add)
  - evidence: signal transform_index=True
- **java-android** (medium): Java / Android bytecode
  - evidence: format jar

## 9. Investigation methodology (decision log)

**1. activate java_analysis** _(module java_analysis, outcome: pending)_
- Discovered: Java jar
- Why it matters: JVM bytecode decompiles almost perfectly to Java
- Evidence: format=jar
- Expected: decompiled sources + constant pool strings
- If it fails: javap -c -p bytecode listing

## 10. Module status

| Module | State | Time (s) | Note |
|---|---|---|---|
| identification | ok |  |  |
| java_analysis | ok | 1.08 |  |
| flag_detection | ok |  |  |

## 11. Reproduction commands

```bash
file -b /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t13_java.jar
file -b --mime-type /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t13_java.jar
xxd -l 64 /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t13_java.jar
jadx --no-debug-info -j 2 --deobf -d /home/gautam/THM/AI/rev-toolkit/benchmarks/runs/train_quick/t13_java/decompiled/jadx /home/gautam/THM/AI/rev-toolkit/sample_challenges/train/t13_java.jar
```

## 12. Manual next steps

1. Read Check.main (sources/p000/Check.java:20): success message (1x); failure message (1x); password/secret (1x)
2. Read Check.checkPassword (sources/p000/Check.java:7): bit/char arithmetic (2x); check/verify routine (1x); int array literal (20 values)
3. Read Check.main @ 0x14 (score 30.2: success message (1x); failure message (1x); password/secret (1x)). Ghidra: press G, enter 0x14. r2: `s 0x14; pdf`.
4. Read Check.checkPassword @ 0x7 (score 9.83: bit/char arithmetic (2x); check/verify routine (1x); int array literal (20 values)). Ghidra: press G, enter 0x7. r2: `s 0x7; pdf`.
5. [position-dependent] Look for the loop counter used as an operand: buf[i] ^ i, buf[i] + i*K
6. [java-android] Decompile; for APKs check native methods / JNI_OnLoad for real logic

## 13. Limitations

- Static heuristics (function boundaries, char-compare reconstruction, stack strings) can produce false positives; confirm in a decompiler.
- Flag candidates with confidence below *high* or status *unverified* are hypotheses.
- No code from the challenge was executed unless practice mode was explicitly enabled.
