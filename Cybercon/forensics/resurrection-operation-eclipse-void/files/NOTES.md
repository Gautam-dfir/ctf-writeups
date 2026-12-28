# RESURRECTION (Operation Eclipse Void) - investigation notes

## Confirmed: "Shattered-Geometry" mechanism identified
- Primary VBR (NTFS boot sector) at partition start (sector 32768, LBA offset
  0x1000000) is zeroed out -> `fsstat`/`mmls` auto-detection fails
  ("Cannot determine file system type").
- NTFS keeps a backup VBR in the LAST sector of the volume (standard
  behavior) -> found intact at absolute offset 1071644160 (partition-relative
  cluster 257535 = last sector of partition, exactly as expected).
- Patched the backup VBR into the primary VBR slot on a working copy
  (`fixed.raw`) -> `fsstat -o 32768 fixed.raw` now cleanly reports NTFS,
  Windows XP version string, MFT at cluster 85845, cluster size 4096,
  partition range 0-257534 clusters. `fls`/`icat`/`istat` all now work.

## Whole-disk non-zero-content mapping (64KB granularity scan of all 1GB)
Only 9 non-zero 64KB-aligned regions exist in the entire 1GB sparse image;
every byte outside these is literally 0x00. All 9 were identified and
examined in full:

1. Disk 0x1000000-0x1030000 = partition clusters 0-48: `$Boot` (legit VBR +
   boot code, standard "An operating system wasn't found" strings, BOOTMGR/
   NTLDR boot config in UTF-16) + `$MFTMirr` (cluster 2, legit FILE0 record).
   Nothing hidden found.
2. 0x1220000-0x1230000 = clusters 544-560: `$Extend/$RmMetadata/$Repair:$Config`
   (TxF CLFS "CrHd" container header, legit structure).
3. 0x1260000-0x1290000 = clusters 608-656: `$Extend/$RmMetadata/$Repair:$Verify`
   (same CLFS "CrHd"-headered container pattern).
4. 0x12c0000-0x12d0000 = clusters 704-720: owned by `$Secure:$SDS` (security
   descriptor stream) - legit SID/ACL binary structures (S-1-5-18 etc.).
5. 0x13c0000-0x13e0000 = clusters 960-992: owned by
   `$Extend/$RmMetadata/$TxfLog/$Tops:$T` (CLFS TOPS file).
6. 0x17d0000-0x1a40000 = clusters 2000-2624 (2.4MB): owned by
   `$TxfLogContainer...002` (inode 35) and a `.regtrans-ms` file (inode 183),
   i.e. TxF transaction log containers. Content here is HIGH ENTROPY
   (7.67 bits/byte), no CLFS "CrHd"/"RCRD" headers found anywhere in it
   (unlike regions 2/3 above which DO have proper CLFS headers) - this is
   the single most suspicious region: it does not look like a normal,
   structured CLFS container, it looks like raw random/encrypted bytes.
   NOT YET DECODED - most promising unexplored lead, see below.
7. 0x15a80000-0x15f90000 = clusters 84608-85904 (5.3MB): `$MFT` (starts at
   cluster 85845 exactly as fsstat reported) + `$LogFile` (inode 2,
   ~4.99MB, full of legitimate "RCRD("/"FILE0" CLFS/NTFS log-record
   signatures). Extracted and fully `strings`-scanned both the raw MFT
   data stream and the $LogFile data stream: no "hiCTF", "SEGMENT",
   "ORDINAL", "PART", "FLAG", "[1".."[5" patterns found anywhere, in
   either ASCII or as literal bytes via regex. This is the "Chrono-Echoes"
   candidate structurally but I could not find an embedded plaintext
   fragment inside it.
8. 0x3fdf0000-0x3fe00000 = last sector of partition: the backup VBR used
   above to fix "Shattered-Geometry". Checked its full strings output:
   only standard NTFS/BOOTMGR boilerplate, nothing hidden in reserved
   fields that I could find.
9. 0x3fff0000-0x40000000: backup GPT header ("EFI PART") at end of disk -
   standard, not examined further (ran out of time to diff it in detail
   against the primary GPT at the very start of the disk, which itself
   is entirely outside our 9 non-zero regions and therefore presumably
   byte-identical/default - WORTH DOUBLE-CHECKING, see below).

## "Unmapped-Voids" (unallocated-but-referenced-by-bitmap-as-free clusters)
Checked the $Bitmap attribute against every region above; found genuinely
*unallocated* (bitmap bit = 0) cluster ranges inside regions 6 and 7's
neighbourhoods (2283-2285, 2609-2623, 84608-84615) but every single byte in
all of those specific clusters is 0x00 - dead end, nothing hidden there
despite being flagged unallocated.

The `Users/Finance_Victim/Desktop/Confidential_Q3` directory (inode 111) has
an anomalous, NTFS-illegal $DATA attribute (128-2) on a *directory* inode,
11,341,824 bytes, whose cluster runlist is corrupted/self-overlapping
(clusters 9046-9061 appear twice consecutively in istat's run list) and
points at cluster ranges (6000-9140+) that fall entirely in the all-zero
part of the disk, well outside any of the 9 real non-zero regions. This is
almost certainly the "Shattered-Geometry" angle applied a SECOND time (a
directory with an illegal non-resident $DATA stream, with a deliberately
corrupted/self-overlapping runlist) - but following that runlist literally
only yields zeros. I ran out of time to work out what the "correct"
(un-shattered) runlist/cluster-range for this file should actually be; this
feels like the strongest remaining lead for a fourth/fifth segment - a
likely next step is to look for a *second*, uncorrupted copy of this same
directory's $DATA runlist elsewhere (e.g. in an older $LogFile transaction
record, which can retain the pre-corruption attribute list for a file that
was subsequently modified - $LogFile redo/undo records literally store
prior attribute bytes).

## Ruled out
- `grep -a -o -i 'hictf{[^}]*}'` and plain `hictf` across the ENTIRE raw
  1GB image: zero matches anywhere. The flag text is not stored as literal
  ASCII anywhere on the disk - it must be derived/decoded from one of the
  binary regions above, not simply read.
- Timestamps ($STANDARD_INFORMATION Created/Modified/Accessed, with full
  100ns-resolution) for ~25 "thematic" files (Incident_Reports,
  Confidential_Q3, all audit_*.xlsx orphans, MIMIKATZ/CHROME/etc. Prefetch
  entries, hosts file): checked for an obvious ASCII-encoding pattern in
  the sub-second digits; found nothing systematic, timestamps look like
  ordinary (if synthetic) sequential activity, not an intentional encoding.
- NTFS directory listing (`fls -r -p`) was fully enumerated (216 lines,
  saved to all_fls.txt in this directory) - no suspicious/unlisted
  file names beyond what's summarized above. `Incident_Reports` and
  `Playbooks` directories are genuinely empty (zero $INDEX entries).
- PowerShell console history (inode 177,
  `Users/SecOps_Analyst/.../ConsoleHost_history.txt`) and
  `Windows/System32/drivers/etc/hosts` fully read: contain plausible
  incident-response flavor text (vssadmin, wevtutil, whoami /priv, a
  "kbdusx.dll" keyboard-layout-hook comment, hosts entries including
  `10.0.0.50 eclipse-void-relay.internal` and `192.168.1.10 dc01.corp.local`)
  but no flag fragments or ordinal tags.

## NOT YET DONE (good next steps if resuming)
1. Diff the primary GPT header/partition-entry array (disk offset 0-1535,
   i.e. protective MBR + LBA1 GPT header + LBA2+ partition array) against
   the backup GPT (region 9, end of disk) byte-for-byte - I confirmed region
   9 exists but never actually pulled and diffed the primary GPT bytes
   (they're in the very first ~1536 bytes of the disk, which is WITHIN our
   "all zero" territory per the 64KB-granularity scan - meaning the primary
   GPT header/partition table is suspiciously **absent/zeroed**, which the
   `mmls` output already worked around via... actually wait, `mmls` DID
   successfully print the primary GPT layout, so the primary GPT metadata
   must be intact; this just means it lives in the very first 64KB disk
   block which non-zero-scanned as entirely zero at MY block size - that's
   a contradiction worth re-checking carefully, since GPT headers/partition
   entries are definitely non-zero data. **I likely made an error excluding
   byte offset 0 from the "9 regions" because the 1GB raw file's very FIRST
   64KB block legitimately contains the protective MBR + primary GPT and
   should have shown as non-zero #10 - re-verify the non-zero-region scan
   code didn't have an off-by-one skipping byte range [0, 65536).**
2. Decode/inspect region 6 (the 2.4MB high-entropy $TxfLogContainer/
   regtrans-ms blob) properly: try XOR-brute-force against short repeating
   keys, try treating it as AES-CBC/CTR with a key derivable from the
   volume serial number (F49E91899E9144D0) or MFT $LogFile Sequence Numbers
   seen throughout istat output, or simply accept it's legitimate random
   CLFS pre-allocation padding (real Windows does zero-pad-then-random-fill
   these containers) and deprioritize it.
3. Pursue the Confidential_Q3 corrupted-runlist lead: parse $LogFile (already
   extracted as logfile.bin, 4997120 bytes, legitimate NTFS transaction
   records) for any REDO/UNDO operation referencing MFT entry 111's $DATA
   attribute, which could reveal the pre-corruption (correct) cluster
   runlist pointing at the real hidden payload location.

## Status: NOT SOLVED
No flag recovered. `submit.sh` was never called since nothing concrete was
found to try. The three named techniques (Shattered-Geometry, Chrono-Echoes,
Unmapped-Voids) map reasonably well to real artifacts on this disk (VBR
corruption+backup-VBR recovery; $MFT/$LogFile; bitmap-unallocated clusters
and the Confidential_Q3 anomalous/corrupted-runlist directory stream
respectively) but I was not able to extract readable flag-fragment text
from any of them in the time available.

## UPDATE: resolved the note-1 concern above
Confirmed: the very first 64KB of the disk (protective MBR + primary GPT
header + primary GPT partition-entry array, all of which live in the first
~2KB) is **entirely 0x00** - genuinely zeroed, not a scan artifact. `mmls`
only produced correct output because libtsk silently falls back to the
*backup* GPT (at the end of the disk) when the primary GPT fails checksum
validation - this is documented sleuthkit behavior, not something I did
manually. So this is the SAME "Shattered-Geometry" pattern (primary
metadata wiped, backup copy intact and recoverable) applied at the
partition-table level in addition to the VBR level - confirms the technique
rather than revealing a new, distinct hiding spot. No extra payload bytes
found in the zeroed primary-GPT region itself (it's actually zero, not
replaced with hidden data).
