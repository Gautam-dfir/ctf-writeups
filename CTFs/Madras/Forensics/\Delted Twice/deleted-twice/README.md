# Deleted Twice

An incident checkpoint survived two deletions of a filesystem note. The crash collector included tentative records, recycled block addresses, and stale copies. Recover the note from the incident capture.

Use the MiniFS format specification to reconstruct the incident view. Submit the recovered 16 bytes as lowercase hex inside `BOOT0{…}`.
