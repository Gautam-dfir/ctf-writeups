# Paper Trail - progress notes

## Confirmed
- chall.pdf is the real published paper (Tobin/Le-Khac/Kechadi, DOI 10.15394/jdfsl.2017.1438),
  13 pages, unmodified VISIBLE text (diffed byte-for-byte against the real original fetched
  via Wayback Machine (archive.org snapshot of commons.erau.edu/cgi/viewcontent.cgi?article=1438&context=jdfsl)
  -> `diff chall_full.txt real_paper2.txt` produces ZERO differences. Text-substitution
  hypothesis is RULED OUT.
- 4 injected objects not in the original: obj 62/73/84/95 (original IDs 179-182; confirmed
  178 is the real paper's highest original object via qpdf --qdf annotations, grep -a
  "Original object ID" | sort -n shows ALL 182 numbers 1..182 present with no 5th extra
  injected object beyond 179-182). They attach extra content streams to pages 3,6,9,12
  (every 3rd of 13), each stream being literally:
  ```
  q BT /F1 1 Tf 3 Tr 1 0 0 1 8 8 Tm
  [() N1 () N2 () N3 ...] TJ   (x4-6 lines per block)
  ET Q
  ```
  render mode 3 = invisible; ALL `()` text strings are genuinely EMPTY (verified against raw
  stream bytes, not just qpdf's view); only the TJ numeric operands carry data. One line per
  block (except block 3/page 12) is anomalously long (23,23,24 nums vs 4-8 for sibling lines)
  — strongly looks like an intentional "payload run" vs decoy padding, but every attempt to
  decode it as bytes has failed (see below).

## Exact numbers (document order)
- Block0/page3/obj62: [-36,-77,-59,9,-9, 31,-71,57,-17, -54,-77,-7,8,-46,24,10,44, 24,24,174,4,89,136,22,76,68,138,142,86,12,82,146,218,127,23,34,169,201,1,142, 80,-74,24,21,41, -73,34,50,2,-59,1,-58]
- Block1/page6/obj73: [-4,-13,2,43,-32,-1,-39, -12,27,35,-13, 22,65,-45,14,-6,55,53, 35,-18,21,203,96,110,16,235,178,162,124,89,68,24,159,61,117,38,158,58,188,1,103, 26,23,-57,42, 9,53,10,-44,10,-34]
- Block2/page9/obj84: [78,30,-57,-17,-2,34,-35,-23, 30,33,63,-48,15,-47,-14,29, -24,-2,250,135,239,169,254,8,176,235,116,67,59,12,130,216,181,215,244,213,176,33,57,246, -35,71,-75,55,-51]
- Block3/page12/obj95: [35,30,-43,-52,-13,-34, 57,-59,25,-45, 20,62,30,-58,54,53, 28,-5,75,39,-4]  (no long line! structurally different)

## Decoding attempts that FAILED
- Direct byte (n & 0xff), full sequence and "long-line only" subsets.
- Single-byte XOR brute force (0-255) over concatenated bytes, all 4 blocks, long-line-only
  subset, and full-sequence -> no "hiCTF" hit anywhere.
- Repeating-key XOR crib-drag: for every start position 0..162 in the 169-byte full sequence
  and every period 1-5, checked whether data[start:start+6] ^ "hiCTF{" is periodic with that
  period -> ZERO matches for period < 6 at any position (period==6 is a vacuous/trivial match,
  ignore those). This is a fairly strong negative result against ANY short periodic-XOR key.
- Cumulative sum mod 256, cumulative XOR -> garbage.
- zlib/raw-deflate decompress on concatenated payload-run bytes -> fails immediately both ways.
- Per-TJ-line sum/first/last value mod 256, per-line count -> no readable pattern.
- abs(n)%26 -> letter with sign->case -> gibberish.
- abs(n)%95+32 (full printable range) -> gibberish.
- Filtering only numbers in 32-126 (direct ASCII) across each block / across all 4 -> gibberish
  short strings, nothing resembling a flag.
- Positive-numbers-only across all blocks, byte and ASCII-filtered -> gibberish.
- Morse-code-by-sign-per-line (negative=dot, positive=dash) -> a few lines coincidentally
  decode to single real letters (C, P, Q, C) but most don't resolve to valid morse patterns at
  all (too many symbols/invalid patterns); almost certainly coincidence, not the real scheme,
  since the "long line" is ~100% positive numbers by construction making it trivially
  all-dashes.
- Book-cipher-style indexing into the page's own extracted text (pdftotext -layout) using the
  numbers as direct or cumulative character-position offsets -> mix of real words/letters and
  noise, not clean — inconclusive, worth another look with more rigor (e.g. word-position
  instead of char-position, or indexing from end of text, or using a DIFFERENT text extraction
  that matches exact glyph positions rather than pdftotext's reflow).

## Most promising unexplored angles
1. The "long line vs short lines" structural split might be a RED HERRING of my own framing —
   worth trying decode schemes that use ALL numbers (short+long) uniformly, not just the
   long-line subset, since several attempts above only targeted the long-line subset.
2. Block 3 (page 12) has NO long line, breaking the pattern of blocks 0-2 — this might mean
   block 3's correct "payload" is distributed differently (e.g. spread across its 4 roughly-
   equal-length lines, each contributing fewer bytes), OR block 3 is the ending/closing
   fragment with naturally less data (e.g. just the closing "}" plus a few trailing chars) —
   worth testing block-3-specific hypotheses in isolation once blocks 0-2's scheme is cracked.
3. Font object /F1 (shared across all 4 blocks) has not been deeply inspected — check its
   /Widths array and /FirstChar/LastChar for anything unusual (even though render mode 3 means
   glyphs never draw, a custom-built font object with abnormal metadata could itself be a
   clue, e.g. if /Widths has been repurposed, or there's a /ToUnicode CMap with suspicious
   mappings despite the TJ strings being empty).
4. Worth checking whether the numbers are meant to index into a STATIC alphabet/table defined
   ELSEWHERE in the challenge (not the paper text) — e.g. common CTF technique: numbers 1-26
   (after some offset/mod) map to a-z, OR map to a specific known string like the paper's own
   TITLE or DOI used as a substitution alphabet/keyword for a keyed Caesar/Vigenere.
5. Have NOT yet tried treating the numbers as Vigenère-keyed shifts against the KNOWN flag
   format "hiCTF{...}" using the block's position/page number as part of the key, nor tried
   assuming the TJ numbers in each SHORT line (not long line) are a short XOR/Vigenere KEY for
   decoding that SAME block's long line (self-contained per-block key) — only tried a couple
   of quick variants of this, not exhaustively.

## Status: UNSOLVED. No flag found, nothing submitted.
