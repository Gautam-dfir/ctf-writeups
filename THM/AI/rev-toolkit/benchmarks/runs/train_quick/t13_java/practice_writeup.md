# Practice writeup – t13_java.jar

_Auto-generated from this run's evidence. Edit before sharing; do not publish writeups for live or unreleased competition challenges._

## Recon

`file` reports: `Java archive data (JAR) Java archive data (JAR)`.

Language indicators: java. Stripped: None.

Strings that stood out:

- `Enter password: ` at offset 0x0
- `Access granted` at offset 0x0
- `Access denied` at offset 0x0

## Locating the check

- `Check.main` @ 0x14: success message (1x); failure message (1x); password/secret (1x); bit/char arithmetic (1x)
- `Check.checkPassword` @ 0x7: bit/char arithmetic (2x); check/verify routine (1x); int array literal (20 values)

## Result

- `flag{j4v4_x0r_idx!!}` – transformation search (xor index (i*3+0x0)), confidence medium, unverified

## Steps to reproduce

1. activate java_analysis – Java jar
