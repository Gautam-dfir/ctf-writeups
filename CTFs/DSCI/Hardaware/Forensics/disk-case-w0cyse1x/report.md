# Disk image investigation

Evidence integrity: verified unchanged

Inventory entries: 12. Deleted entries: 2.

## Partition map

|Volume|Type|Byte offset|Bytes|Filesystem|
|---|---|---:|---:|---|
|volume|volume|0|8409600|vfat|

## Flag candidates


## Volume observations

    {"volume": {"signature_probe": {"DEVNAME": "/home/gautam/CTFs/DSCI/Forensics/disk.img", "SEC_TYPE": "msdos", "LABEL_FATBOOT": "EXFIL-OPS", "LABEL": "EXFIL-OPS", "UUID": "4471-C0DE", "VERSION": "FAT16", "FSBLOCKSIZE": "2048", "BLOCK_SIZE": "512", "FSSIZE": "8409600", "TYPE": "vfat", "USAGE": "filesystem"}, "fsstat": "FILE SYSTEM INFORMATION\n--------------------------------------------\nFile System Type: FAT16\n\nOEM Name: MSDOS5.0\nVolume ID: 0x4471c0de\nVolume Label (Boot Sector): EXFIL-OPS  \nVolume Label (Root Directory): EXFIL-OPS  \nFile System Type Label: FAT16   \n\nSectors before file system: 0\n\nFile System Layout (in sectors)\nTotal Range: 0 - 16424\n* Reserved: 0 - 0\n** Boot Sector: 0\n* FAT 0: 1 - 16\n* FAT 1: 17 - 32\n* Data Area: 33 - 16424\n** Root Directory: 33 - 64\n** Cluster Area: 65 - 16424\n\nMETADATA INFORMATION\n--------------------------------------------\nRange: 2 - 262278\nRoot Directory: 2\n\nCONTENT INFORMATION\n--------------------------------------------\nSector Size: 512\nCluster Size: 2048\nTotal Cluster Range: 2 - 4091\n\nFAT CONTENTS (in sectors)\n--------------------------------------------\n65-68 (4) -> EOF\n69-72 (4) -> EOF\n73-76 (4) -> EOF\n77-80 (4) -> EOF\n81-84 (4) -> 93\n85-88 (4) -> EOF\n89-92 (4) -> EOF\n93-96 (4) -> 113\n97-100 (4) -> 85\n101-104 (4) -> 89\n105-108 (4) -> 97\n109-112 (4) -> 101\n113-116 (4) -> EOF\n117-120 (4) -> 105\n121-124 (4) -> 109\n125-128 (4) -> 117\n129-132 (4) -> 121\n", "recovery_provenance": [{"path": "/_LDDRFT.GZ (deleted)", "inode": "9", "size": 2048, "hash": "618f38647db559bb410ca0733744a05c1f12a8b40e269c56868e015e22facfeb", "command": "icat -r -b 512 -o 0 /home/gautam/CTFs/DSCI/Forensics/disk.img 9", "physical_offset": null}, {"path": "/_ROPPLAN.GZ (deleted)", "inode": "10", "size": 2048, "hash": "5d81ff9ddf590144447481def5a8372c09a389aac71f7a720466619cafcceacb", "command": "icat -r -b 512 -o 0 /home/gautam/CTFs/DSCI/Forensics/disk.img 10", "physical_offset": null}], "duplicate_content": {}, "largest": [["/$FAT1", 8192], ["/$FAT2", 8192], ["/ROUTES.LOG", 4583], ["/$MBR", 512], ["/MEETING.TXT", 345], ["/README.TXT", 279], ["/CLEANUP.BAT", 84], ["/BUDGET.CSV", 81], ["/EXFIL-OPS   (Volume Label Entry)", 0], ["/$OrphanFiles", 0]], "recent": ["/EXFIL-OPS   (Volume Label Entry)", "/README.TXT", "/MEETING.TXT", "/BUDGET.CSV", "/CLEANUP.BAT", "/ROUTES.LOG", "/$MBR", "/$FAT1", "/$FAT2", "/$OrphanFiles"], "hidden_entries": 0, "empty_files": 1, "entry_types": {"file": 6, "v/v---------": 3, "V/V---------": 1}}}

## Findings

    {"id": "F00001", "priority": "medium", "confidence": "lead", "description": "Extension differs from signature", "partition": "volume", "path": "/_LDDRFT.GZ (deleted)", "offset": 0, "offset_space": "file/member", "size": 16, "sha256": "de3c8a4b8f0f81317bf1bb8ade6fb5ec5a6b36baf571bbc97ec241e0e7f57950", "evidence": ".gz (deleted) with gzip header", "tool": "content inspection", "reproduction": "icat -r -b 512 -o 0 /home/gautam/CTFs/DSCI/Forensics/disk.img 9", "next_step": "Inspect the referenced bytes and surrounding structure.", "limitations": ""}
    {"id": "F00002", "priority": "medium", "confidence": "lead", "description": "Extension differs from signature", "partition": "volume", "path": "/_ROPPLAN.GZ (deleted)", "offset": 0, "offset_space": "file/member", "size": 16, "sha256": "1c8bc38bf6a06db44fba05ea5207420b1729a5d29ab739b545ce1aa83cbd1953", "evidence": ".gz (deleted) with gzip header", "tool": "content inspection", "reproduction": "icat -r -b 512 -o 0 /home/gautam/CTFs/DSCI/Forensics/disk.img 10", "next_step": "Inspect the referenced bytes and surrounding structure.", "limitations": ""}

## Coverage and limitations

- Content parser stopped at '/_LDDRFT.GZ (deleted)': Compressed file ended before the end-of-stream marker was reached
- Content parser stopped at '/_ROPPLAN.GZ (deleted)': Compressed file ended before the end-of-stream marker was reached
- volume: read-only mount unavailable (privileges or loop devices). Using parser results.

## Inventory

    {"partition": "volume", "path": "/EXFIL-OPS   (Volume Label Entry)", "inode": "3", "kind": "file", "deleted": false, "size": 0, "mode": "r/rrwxrwxrwx", "uid": "0", "gid": "0", "mtime": "1707657904", "hidden": false}
    {"partition": "volume", "path": "/README.TXT", "inode": "4", "kind": "file", "deleted": false, "size": 279, "mode": "r/rrwxrwxrwx", "uid": "0", "gid": "0", "mtime": "1707657904", "hidden": false, "sha256": "7d9ab94e1288517db19bbb76331d991907061a26b9d956bc6ee3ffb93932d4d4"}
    {"partition": "volume", "path": "/MEETING.TXT", "inode": "5", "kind": "file", "deleted": false, "size": 345, "mode": "r/rrwxrwxrwx", "uid": "0", "gid": "0", "mtime": "1707657904", "hidden": false, "sha256": "8d285e51a7a46e5b56dd8645340169b8e1b81c06d3b668e0542833bacc16db60"}
    {"partition": "volume", "path": "/BUDGET.CSV", "inode": "6", "kind": "file", "deleted": false, "size": 81, "mode": "r/rrwxrwxrwx", "uid": "0", "gid": "0", "mtime": "1707657904", "hidden": false, "sha256": "43733f868854386183d42c9cc683a4ab50e839741919eb148cbbad758075346c"}
    {"partition": "volume", "path": "/CLEANUP.BAT", "inode": "7", "kind": "file", "deleted": false, "size": 84, "mode": "r/rrwxrwxrwx", "uid": "0", "gid": "0", "mtime": "1707657904", "hidden": false, "sha256": "660da00661ec8e5fc8ef188be169aaf3b682b26c46639ab845cc794f36d30340"}
    {"partition": "volume", "path": "/ROUTES.LOG", "inode": "8", "kind": "file", "deleted": false, "size": 4583, "mode": "r/rrwxrwxrwx", "uid": "0", "gid": "0", "mtime": "1707657904", "hidden": false, "sha256": "6ce72e8322c98e9c7af17246e148c127a9349f8267a9fc86da675e6af9ea262d"}
    {"partition": "volume", "path": "/_LDDRFT.GZ (deleted)", "inode": "9", "kind": "file", "deleted": true, "size": 8437, "mode": "r/rrwxrwxrwx", "uid": "0", "gid": "0", "mtime": "1707657904", "hidden": false, "sha256": "618f38647db559bb410ca0733744a05c1f12a8b40e269c56868e015e22facfeb"}
    {"partition": "volume", "path": "/_ROPPLAN.GZ (deleted)", "inode": "10", "kind": "file", "deleted": true, "size": 8422, "mode": "r/rrwxrwxrwx", "uid": "0", "gid": "0", "mtime": "1707657904", "hidden": false, "sha256": "5d81ff9ddf590144447481def5a8372c09a389aac71f7a720466619cafcceacb"}
    {"partition": "volume", "path": "/$MBR", "inode": "262275", "kind": "v/v---------", "deleted": false, "size": 512, "mode": "v/v---------", "uid": "0", "gid": "0", "mtime": "0", "hidden": false}
    {"partition": "volume", "path": "/$FAT1", "inode": "262276", "kind": "v/v---------", "deleted": false, "size": 8192, "mode": "v/v---------", "uid": "0", "gid": "0", "mtime": "0", "hidden": false}
    {"partition": "volume", "path": "/$FAT2", "inode": "262277", "kind": "v/v---------", "deleted": false, "size": 8192, "mode": "v/v---------", "uid": "0", "gid": "0", "mtime": "0", "hidden": false}
    {"partition": "volume", "path": "/$OrphanFiles", "inode": "262278", "kind": "V/V---------", "deleted": false, "size": 0, "mode": "V/V---------", "uid": "0", "gid": "0", "mtime": "0", "hidden": false}
