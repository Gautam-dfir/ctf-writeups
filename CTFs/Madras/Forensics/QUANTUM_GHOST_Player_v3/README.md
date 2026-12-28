# QUANTUM GHOST V3 — CHRONO SYNAPSE

**Category:** Forensics / JPEG Steganography / Multi-Domain Evidence Reconstruction
**Incident:** `QG-V3-CHRONO-SYNAPSE`
**Target State:** `ACTIVE_POST_REKEY_RECONCILED`

## Scenario

Twelve field photographs (`gallery/*.jpg`) were captured across four unsynchronized sensor nodes
(`NODE-01` through `NODE-04`) during a firmware rekeying, clock-drift, and RTC step-reset incident.
Multiple historical, quarantined, shadow, and superseded record versions coexist inside disjoint
JPEG quantized DCT domains alongside physical readout anomalies.

Do not treat filenames, EXIF orientation tags, metadata comments, or appended trailers as authoritative.

## Objective

Recover the exact genuine 256-bit flag (`flag{64 lowercase hex characters}`) corresponding to the
active post-rekeying reconciled incident state documented in `evidence/target_incident.json`.

See `SPECS.md` for hardware encoding conventions, calibration protocols, error correction,
key derivation, clock calibration, and replacement/quorum semantics.
