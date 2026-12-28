# Salt Ledger

The displayed ledger changed one row after publication. Identify the exact committed bytes for leaf position 2 (positions start at 0), then submit its Merkle proof to `check.py`. For a valid target proof, the checker formats the submitted committed bytes as the flag: replace separators with underscores and wrap as `BOOT0{...}`.

Read `serialization.md`, `disclosures.json`, and `candidates.txt`. Hashes are SHA-256. This toy tree uses four leaves and the domain tags shown in the spec. Run with Python 3: `python3 check.py '<record>' <sibling0hex> <sibling1hex>`.
