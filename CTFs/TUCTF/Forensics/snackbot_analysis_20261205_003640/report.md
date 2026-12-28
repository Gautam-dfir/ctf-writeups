# Git Forensic Analysis Report

- **Evidence:** `/home/gautam/CTFs/TUCTF/Forensics/snackbot` (worktree_repository → analysed as worktree_repository)
- **Mode:** standard · **Started:** 2026-12-04T19:06:40+00:00 · **Finished:** 2026-12-04T19:06:40+00:00
- **Git:** git version 2.53.0 · **Integrity after analysis:** **UNCHANGED**
- **Findings:** 8 confirmed, 58 leads, 2 flag candidate(s)

## Flag candidates

| Status | Confidence | Value | First location | Encodings |
|---|---|---|---|---|
| confirmed | high | `TUCTF{y0u_f0und_th3_d4ngl1ng_c0mm1t}` | commit  80fe9e7cfa | plain |
| confirmed | high | `flag{r0t4t3d_2019_r3m3mb3r_0f_s3rv1c3}` | commit  84f16a0100 | plain |

## Decision log

- **FIRED** `raw-parser-fallback` — git failed/corruption detected (git_failed=False, corrupt=0, fsck_errors=70) → raw on-disk parser (zlib + delta reconstruction)
- skipped `shallow-history` — repository is not shallow; full local history available
- skipped `missing-objects` — no missing objects
- **FIRED** `deleted-file-recovery` — 2 deletion event(s) found in commit diffs — recover every historical version → recovery.deleted_files
- skipped `reflog-analysis` — no .git/logs (fresh clone, bare repo, bundle or expired reflogs)
- **FIRED** `unreachable-recovery` — 3 unreachable and 0 reflog-only commit(s) — inspect their trees and blobs before gc destroys them → objects.recover_unreachable
- skipped `stash-analysis` — no refs/stash and no dropped-stash pattern among unreachable commits
- skipped `branch-comparison` — no branch contains unique commits
- skipped `packfile-analysis` — no packfiles (all objects loose)
- **FIRED** `index-analysis` — an index exists — staged-but-uncommitted content may only exist there → index.run
- **FIRED** `hidden-locations` — always inspect special .git files, hooks, reflog text and ref names → metadata.hidden_locations
- skipped `notes-and-replace` — no notes or replace refs
- skipped `lfs` — no LFS pointers
- skipped `submodules` — no submodule references
- **FIRED** `worktree-files` — a working tree exists — untracked/ignored files are in no git object → metadata.worktree
- **FIRED** `deep-decoding` — checking blobs that consist entirely of encoded text → deep decoding pass
- skipped `all-historical-versions` — not part of standard mode (use --deep / --mode)
- **FIRED** `secret-report` — report sensitive data across all object versions (+gitleaks if available) → secrets.report
- skipped `server-side-api` — network disabled or no --github-repo (default)

## Confirmed findings (8)

### F-0065 · Flag candidate: TUCTF{y0u_f0und_th3_d4ngl1ng_c0mm1t}

- **Category:** flag · **Severity:** high · **Confidence:** high
- **Description:** Pattern user-format:TUCTF{...}; found in 1 location(s); encodings: plain.
- **Location:** `commit`
- **Commit:** `80fe9e7cfa8326aca34f0513f50f2c23c499531f`
- **Object:** `80fe9e7cfa8326aca34f0513f50f2c23c499531f`
- **Evidence:**
  - `[commit]  obj=80fe9e7cfa commit=80fe9e7cfa reach=unreachable enc=plain line=6`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git cat-file -p 80fe9e7cfa8326aca34f0513f50f2c23c499531f`
- **Next step:** Verify manually with the reproduction command; check other locations for variants.

### F-0066 · Flag candidate: flag{r0t4t3d_2019_r3m3mb3r_0f_s3rv1c3}

- **Category:** flag · **Severity:** high · **Confidence:** high
- **Description:** Pattern common-format; found in 1 location(s); encodings: plain.
- **Location:** `commit`
- **Commit:** `84f16a010077efb2ff2470e211dc7c193105b410`
- **Object:** `84f16a010077efb2ff2470e211dc7c193105b410`
- **Evidence:**
  - `[commit]  obj=84f16a0100 commit=84f16a0100 reach=unreachable enc=plain line=6`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git cat-file -p 84f16a010077efb2ff2470e211dc7c193105b410`
- **Next step:** Verify manually with the reproduction command; check other locations for variants.

### F-0004 · Repository has missing or corrupt objects

- **Category:** integrity · **Severity:** medium · **Confidence:** high
- **Description:** 0 missing object(s); fsck errors: error: refs/._tags: badRefName: invalid refname format; error: refs/._tags: badRefContent: ; error: refs/._heads: badRefName: invalid refname format; error: refs/._heads: badRefContent: ; error: refs/heads/._main: badRefName: invalid refname format
- **Location:** `.git/objects`
- **Evidence:**
  - `error: refs/._tags: badRefName: invalid refname format`
  - `error: refs/._tags: badRefContent: `
  - `error: refs/._heads: badRefName: invalid refname format`
  - `error: refs/._heads: badRefContent: `
  - `error: refs/heads/._main: badRefName: invalid refname format`
  - `error: refs/heads/._main: badRefContent: `
  - `bad sha1 file: /home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git/objects/00/._0facda641b977c586240045bf926ca0d43f72f`
  - `bad sha1 file: /home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git/objects/01/._f0048904c3e1d0ecb4d5fe1b7f1bf182b2e83c`
  - `bad sha1 file: /home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git/objects/04/._1f49886fa3349cd6f40a1db7f40c80226a3021`
  - `bad sha1 file: /home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git/objects/06/._0171c6b7593aa2437537067fae6fadf6c0f307`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git fsck --full`
- **Next step:** Use the raw parser output (recovered_objects/raw) and git's 'recover-corrupted-object-harder' howto for byte-level repair.
- **Limitations:** Content of missing objects cannot be recovered from this evidence.

### F-0021 · Dangling commit: 36d61bc13f “temp creds (do not ship): AWS_SECRET_KEYAKIA...le4k3d... (not the flag)”

- **Category:** objects · **Severity:** medium · **Confidence:** high
- **Description:** Commit 36d61bc13f0fb084ddeb00eb313080be1e018304 is unreachable (not reachable from any ref). 0 file(s) with content unique to lost history recovered.
- **Commit:** `36d61bc13f0fb084ddeb00eb313080be1e018304`
- **Object:** `36d61bc13f0fb084ddeb00eb313080be1e018304`
- **Evidence:**
  - `author: Dev <dev@snackbot.local>`
  - `message: temp creds (do not ship): AWS_SECRET_KEYAKIA...le4k3d... (not the flag)`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git show --stat -p --no-ext-diff --no-textconv 36d61bc13f0fb084ddeb00eb313080be1e018304`
- **Next step:** Inspect the diff; determine whether it was lost by reset, amend, rebase, branch deletion or stash drop (see reflog/stash findings).
- **Limitations:** Unreachable objects disappear after gc/prune on the source system.

### F-0022 · Dangling commit: 80fe9e7cfa “oops left the real flag in here: TUCTF{y0u_f0und_th3_d4ngl1ng_c0mm1t}”

- **Category:** objects · **Severity:** medium · **Confidence:** high
- **Description:** Commit 80fe9e7cfa8326aca34f0513f50f2c23c499531f is unreachable (not reachable from any ref). 0 file(s) with content unique to lost history recovered.
- **Commit:** `80fe9e7cfa8326aca34f0513f50f2c23c499531f`
- **Object:** `80fe9e7cfa8326aca34f0513f50f2c23c499531f`
- **Evidence:**
  - `author: Dev <dev@snackbot.local>`
  - `message: oops left the real flag in here: TUCTF{y0u_f0und_th3_d4ngl1ng_c0mm1t}`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git show --stat -p --no-ext-diff --no-textconv 80fe9e7cfa8326aca34f0513f50f2c23c499531f`
- **Next step:** Inspect the diff; determine whether it was lost by reset, amend, rebase, branch deletion or stash drop (see reflog/stash findings).
- **Limitations:** Unreachable objects disappear after gc/prune on the source system.

### F-0023 · Dangling commit: 84f16a0100 “old flag from last year: flag{r0t4t3d_2019_r3m3mb3r_0f_s3rv1c3}”

- **Category:** objects · **Severity:** medium · **Confidence:** high
- **Description:** Commit 84f16a010077efb2ff2470e211dc7c193105b410 is unreachable (not reachable from any ref). 0 file(s) with content unique to lost history recovered.
- **Commit:** `84f16a010077efb2ff2470e211dc7c193105b410`
- **Object:** `84f16a010077efb2ff2470e211dc7c193105b410`
- **Evidence:**
  - `author: Dev <dev@snackbot.local>`
  - `message: old flag from last year: flag{r0t4t3d_2019_r3m3mb3r_0f_s3rv1c3}`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git show --stat -p --no-ext-diff --no-textconv 84f16a010077efb2ff2470e211dc7c193105b410`
- **Next step:** Inspect the diff; determine whether it was lost by reset, amend, rebase, branch deletion or stash drop (see reflog/stash findings).
- **Limitations:** Unreachable objects disappear after gc/prune on the source system.

### F-0019 · Deleted file recovered: config.yaml

- **Category:** deleted-files · **Severity:** low · **Confidence:** high
- **Description:** config.yaml was created 2024-03-09T16:00:00+00:00, modified 0x, deleted in 1 commit(s) (64c60908f7). 1 version(s) recovered.
- **Location:** `config.yaml`
- **Commit:** `64c60908f79d9fa312f2e687273b797743cf93c6`
- **Object:** `417d3c8aa8d39e96da31848b8c66866577ab9f33`
- **Evidence:**
  - `recovered_files/deleted/config.yaml__64c60908_417d3c8a sha256=af09ecc973b4ccea…`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git show 64c60908f79d9fa312f2e687273b797743cf93c6^:config.yaml`
- **Next step:** Review recovered versions in output/recovered_files/deleted/.
- **Limitations:** Versions whose blobs are missing (shallow/partial clone, pruned) cannot be recovered.

### F-0020 · Deleted file recovered: debug.py

- **Category:** deleted-files · **Severity:** low · **Confidence:** high
- **Description:** debug.py was created 2024-03-02T16:00:00+00:00, modified 0x, deleted in 1 commit(s) (7a3487a74e). 1 version(s) recovered.
- **Location:** `debug.py`
- **Commit:** `7a3487a74e34fe1e726492ad86e2da777567e378`
- **Object:** `90537c9e02d762b65d81cca17256a130225af148`
- **Evidence:**
  - `recovered_files/deleted/debug.py__b1e6e465_90537c9e sha256=aa01e95ff54db075…`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git show 7a3487a74e34fe1e726492ad86e2da777567e378^:debug.py`
- **Next step:** Review recovered versions in output/recovered_files/deleted/.
- **Limitations:** Versions whose blobs are missing (shallow/partial clone, pruned) cannot be recovered.


## Potential leads (58)

### F-0001 · Broken or ignored reference

- **Category:** refs · **Severity:** medium · **Confidence:** medium
- **Description:** refs/._tags contains '\x00\x05\x16\x07\x00\x02\x00\x00Mac OS X        \x00\x02\x00\x00\x00\t\x00\x00\x002\x00\x00\x00q\x00\x00\x00\x02\x00\x00\x00�\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00ATTR\x00\x00\x00\x00\x00\x00\x00�\x00\x00\x00�\x00\x00\x00\x0b\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01' but git does not list it (points to a missing/invalid object or has an invalid name).
- **Location:** `.git/refs/._tags`
- **Evidence:**
  - `    Mac OS X            	   2   q      �                                      ATTR       �   �                     �     com.apple.provenance  e�YO�:>�`
- **Reproduce:** `cat output/workspace/.../refs/._tags`
- **Next step:** Check whether the target object exists (git cat-file -t) or whether the value itself hides data.
- **Limitations:** Raw parsing only covers the files ref backend.

### F-0002 · Broken or ignored reference

- **Category:** refs · **Severity:** medium · **Confidence:** medium
- **Description:** refs/._heads contains '\x00\x05\x16\x07\x00\x02\x00\x00Mac OS X        \x00\x02\x00\x00\x00\t\x00\x00\x002\x00\x00\x00q\x00\x00\x00\x02\x00\x00\x00�\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00ATTR\x00\x00\x00\x00\x00\x00\x00�\x00\x00\x00�\x00\x00\x00\x0b\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01' but git does not list it (points to a missing/invalid object or has an invalid name).
- **Location:** `.git/refs/._heads`
- **Evidence:**
  - `    Mac OS X            	   2   q      �                                      ATTR       �   �                     �     com.apple.provenance  e�YO�:>�`
- **Reproduce:** `cat output/workspace/.../refs/._heads`
- **Next step:** Check whether the target object exists (git cat-file -t) or whether the value itself hides data.
- **Limitations:** Raw parsing only covers the files ref backend.

### F-0003 · Broken or ignored reference

- **Category:** refs · **Severity:** medium · **Confidence:** medium
- **Description:** refs/heads/._main contains '\x00\x05\x16\x07\x00\x02\x00\x00Mac OS X        \x00\x02\x00\x00\x00\t\x00\x00\x002\x00\x00\x00q\x00\x00\x00\x02\x00\x00\x00�\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00ATTR\x00\x00\x00\x00\x00\x00\x00�\x00\x00\x00�\x00\x00\x00\x0b\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01' but git does not list it (points to a missing/invalid object or has an invalid name).
- **Location:** `.git/refs/heads/._main`
- **Evidence:**
  - `    Mac OS X            	   2   q      �                                      ATTR       �   �                     �     com.apple.provenance  e�YO�:>�`
- **Reproduce:** `cat output/workspace/.../refs/heads/._main`
- **Next step:** Check whether the target object exists (git cat-file -t) or whether the value itself hides data.
- **Limitations:** Raw parsing only covers the files ref backend.

### F-0008 · Commit anomaly (older-than-parent): 041f49886f

- **Category:** commits · **Severity:** medium · **Confidence:** medium
- **Description:** committer date earlier than parent 7a3487a74e (2024-03-06T16:00:00+00:00)
- **Commit:** `041f49886fa3349cd6f40a1db7f40c80226a3021`
- **Object:** `041f49886fa3349cd6f40a1db7f40c80226a3021`
- **Branch:** `main`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git cat-file -p 041f49886fa3349cd6f40a1db7f40c80226a3021`
- **Next step:** Review the commit diff and correlate with reflog/timeline.
- **Limitations:** Timestamps are client-supplied and can be forged; anomalies are indicators, not proof.

### F-0009 · Commit anomaly (older-than-parent): 37a41082ee

- **Category:** commits · **Severity:** medium · **Confidence:** medium
- **Description:** committer date earlier than parent 64c60908f7 (2024-03-08T16:00:00+00:00)
- **Commit:** `37a41082ee301340b1a4f16d06f25fbaebec1463`
- **Object:** `37a41082ee301340b1a4f16d06f25fbaebec1463`
- **Branch:** `main`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git cat-file -p 37a41082ee301340b1a4f16d06f25fbaebec1463`
- **Next step:** Review the commit diff and correlate with reflog/timeline.
- **Limitations:** Timestamps are client-supplied and can be forged; anomalies are indicators, not proof.

### F-0010 · Commit anomaly (older-than-parent): 43be670acd

- **Category:** commits · **Severity:** medium · **Confidence:** medium
- **Description:** committer date earlier than parent f2d357999e (2024-03-08T16:00:00+00:00)
- **Commit:** `43be670acdef2ff3681e73a7886e48ac0e2baf12`
- **Object:** `43be670acdef2ff3681e73a7886e48ac0e2baf12`
- **Branch:** `main`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git cat-file -p 43be670acdef2ff3681e73a7886e48ac0e2baf12`
- **Next step:** Review the commit diff and correlate with reflog/timeline.
- **Limitations:** Timestamps are client-supplied and can be forged; anomalies are indicators, not proof.

### F-0011 · Commit anomaly (older-than-parent): 64c60908f7

- **Category:** commits · **Severity:** medium · **Confidence:** medium
- **Description:** committer date earlier than parent 45b1aa945b (2024-03-09T16:00:00+00:00)
- **Commit:** `64c60908f79d9fa312f2e687273b797743cf93c6`
- **Object:** `64c60908f79d9fa312f2e687273b797743cf93c6`
- **Branch:** `main`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git cat-file -p 64c60908f79d9fa312f2e687273b797743cf93c6`
- **Next step:** Review the commit diff and correlate with reflog/timeline.
- **Limitations:** Timestamps are client-supplied and can be forged; anomalies are indicators, not proof.

### F-0012 · Commit anomaly (older-than-parent): b1e6e465d2

- **Category:** commits · **Severity:** medium · **Confidence:** medium
- **Description:** committer date earlier than parent f3f1197b0f (2024-03-03T16:00:00+00:00)
- **Commit:** `b1e6e465d25bb6b1c6eafef0e3ebe68091d0b248`
- **Object:** `b1e6e465d25bb6b1c6eafef0e3ebe68091d0b248`
- **Branch:** `main`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git cat-file -p b1e6e465d25bb6b1c6eafef0e3ebe68091d0b248`
- **Next step:** Review the commit diff and correlate with reflog/timeline.
- **Limitations:** Timestamps are client-supplied and can be forged; anomalies are indicators, not proof.

### F-0013 · Commit anomaly (older-than-parent): f3f1197b0f

- **Category:** commits · **Severity:** medium · **Confidence:** medium
- **Description:** committer date earlier than parent 37a41082ee (2024-03-05T16:00:00+00:00)
- **Commit:** `f3f1197b0fa9ba003f505502faace07cdf878eee`
- **Object:** `f3f1197b0fa9ba003f505502faace07cdf878eee`
- **Branch:** `main`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git cat-file -p f3f1197b0fa9ba003f505502faace07cdf878eee`
- **Next step:** Review the commit diff and correlate with reflog/timeline.
- **Limitations:** Timestamps are client-supplied and can be forged; anomalies are indicators, not proof.

### F-0024 · Non-standard entry in .git: ._COMMIT_EDITMSG

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Files that git does not create are a strong indicator of planted data.
- **Location:** `.git/._COMMIT_EDITMSG`
- **Reproduce:** `ls -la '<gitdir>/._COMMIT_EDITMSG'; xxd '<gitdir>/._COMMIT_EDITMSG' | head`
- **Next step:** Inspect the content manually.

### F-0025 · Non-standard entry in .git: ._HEAD

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Files that git does not create are a strong indicator of planted data.
- **Location:** `.git/._HEAD`
- **Reproduce:** `ls -la '<gitdir>/._HEAD'; xxd '<gitdir>/._HEAD' | head`
- **Next step:** Inspect the content manually.

### F-0026 · Non-standard entry in .git: ._ORIG_HEAD

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Files that git does not create are a strong indicator of planted data.
- **Location:** `.git/._ORIG_HEAD`
- **Reproduce:** `ls -la '<gitdir>/._ORIG_HEAD'; xxd '<gitdir>/._ORIG_HEAD' | head`
- **Next step:** Inspect the content manually.

### F-0027 · Non-standard entry in .git: ._config

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Files that git does not create are a strong indicator of planted data.
- **Location:** `.git/._config`
- **Reproduce:** `ls -la '<gitdir>/._config'; xxd '<gitdir>/._config' | head`
- **Next step:** Inspect the content manually.

### F-0028 · Non-standard entry in .git: ._description

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Files that git does not create are a strong indicator of planted data.
- **Location:** `.git/._description`
- **Reproduce:** `ls -la '<gitdir>/._description'; xxd '<gitdir>/._description' | head`
- **Next step:** Inspect the content manually.

### F-0029 · Non-standard entry in .git: ._hooks

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Files that git does not create are a strong indicator of planted data.
- **Location:** `.git/._hooks`
- **Reproduce:** `ls -la '<gitdir>/._hooks'; xxd '<gitdir>/._hooks' | head`
- **Next step:** Inspect the content manually.

### F-0030 · Non-standard entry in .git: ._index

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Files that git does not create are a strong indicator of planted data.
- **Location:** `.git/._index`
- **Reproduce:** `ls -la '<gitdir>/._index'; xxd '<gitdir>/._index' | head`
- **Next step:** Inspect the content manually.

### F-0031 · Non-standard entry in .git: ._info

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Files that git does not create are a strong indicator of planted data.
- **Location:** `.git/._info`
- **Reproduce:** `ls -la '<gitdir>/._info'; xxd '<gitdir>/._info' | head`
- **Next step:** Inspect the content manually.

### F-0032 · Non-standard entry in .git: ._objects

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Files that git does not create are a strong indicator of planted data.
- **Location:** `.git/._objects`
- **Reproduce:** `ls -la '<gitdir>/._objects'; xxd '<gitdir>/._objects' | head`
- **Next step:** Inspect the content manually.

### F-0033 · Non-standard entry in .git: ._refs

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Files that git does not create are a strong indicator of planted data.
- **Location:** `.git/._refs`
- **Reproduce:** `ls -la '<gitdir>/._refs'; xxd '<gitdir>/._refs' | head`
- **Next step:** Inspect the content manually.

### F-0034 · Non-standard entry in .git: lost-found

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Files that git does not create are a strong indicator of planted data.
- **Location:** `.git/lost-found`
- **Reproduce:** `ls -la '<gitdir>/lost-found'; xxd '<gitdir>/lost-found' | head`
- **Next step:** Inspect the content manually.

### F-0035 · Garbage in objects/: ._45

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._45`
- **Reproduce:** `ls -la '<gitdir>/objects/._45'`

### F-0036 · Garbage in objects/: ._0c

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._0c`
- **Reproduce:** `ls -la '<gitdir>/objects/._0c'`

### F-0037 · Garbage in objects/: ._04

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._04`
- **Reproduce:** `ls -la '<gitdir>/objects/._04'`

### F-0038 · Garbage in objects/: ._00

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._00`
- **Reproduce:** `ls -la '<gitdir>/objects/._00'`

### F-0039 · Garbage in objects/: ._b1

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._b1`
- **Reproduce:** `ls -la '<gitdir>/objects/._b1'`

### F-0040 · Garbage in objects/: ._84

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._84`
- **Reproduce:** `ls -la '<gitdir>/objects/._84'`

### F-0041 · Garbage in objects/: ._15

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._15`
- **Reproduce:** `ls -la '<gitdir>/objects/._15'`

### F-0042 · Garbage in objects/: ._80

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._80`
- **Reproduce:** `ls -la '<gitdir>/objects/._80'`

### F-0043 · Garbage in objects/: ._f2

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._f2`
- **Reproduce:** `ls -la '<gitdir>/objects/._f2'`

### F-0044 · Garbage in objects/: ._info

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._info`
- **Reproduce:** `ls -la '<gitdir>/objects/._info'`

### F-0045 · Garbage in objects/: ._cf

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._cf`
- **Reproduce:** `ls -la '<gitdir>/objects/._cf'`

### F-0046 · Garbage in objects/: ._fc

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._fc`
- **Reproduce:** `ls -la '<gitdir>/objects/._fc'`

### F-0047 · Garbage in objects/: ._8a

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._8a`
- **Reproduce:** `ls -la '<gitdir>/objects/._8a'`

### F-0048 · Garbage in objects/: ._36

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._36`
- **Reproduce:** `ls -la '<gitdir>/objects/._36'`

### F-0049 · Garbage in objects/: ._91

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._91`
- **Reproduce:** `ls -la '<gitdir>/objects/._91'`

### F-0050 · Garbage in objects/: ._41

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._41`
- **Reproduce:** `ls -la '<gitdir>/objects/._41'`

### F-0051 · Garbage in objects/: ._9c

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._9c`
- **Reproduce:** `ls -la '<gitdir>/objects/._9c'`

### F-0052 · Garbage in objects/: ._f3

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._f3`
- **Reproduce:** `ls -la '<gitdir>/objects/._f3'`

### F-0053 · Garbage in objects/: ._79

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._79`
- **Reproduce:** `ls -la '<gitdir>/objects/._79'`

### F-0054 · Garbage in objects/: ._37

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._37`
- **Reproduce:** `ls -la '<gitdir>/objects/._37'`

### F-0055 · Garbage in objects/: ._e1

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._e1`
- **Reproduce:** `ls -la '<gitdir>/objects/._e1'`

### F-0056 · Garbage in objects/: ._43

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._43`
- **Reproduce:** `ls -la '<gitdir>/objects/._43'`

### F-0057 · Garbage in objects/: ._01

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._01`
- **Reproduce:** `ls -la '<gitdir>/objects/._01'`

### F-0058 · Garbage in objects/: ._a7

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._a7`
- **Reproduce:** `ls -la '<gitdir>/objects/._a7'`

### F-0059 · Garbage in objects/: ._pack

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._pack`
- **Reproduce:** `ls -la '<gitdir>/objects/._pack'`

### F-0060 · Garbage in objects/: ._7a

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._7a`
- **Reproduce:** `ls -la '<gitdir>/objects/._7a'`

### F-0061 · Garbage in objects/: ._64

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._64`
- **Reproduce:** `ls -la '<gitdir>/objects/._64'`

### F-0062 · Garbage in objects/: ._e7

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._e7`
- **Reproduce:** `ls -la '<gitdir>/objects/._e7'`

### F-0063 · Garbage in objects/: ._90

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._90`
- **Reproduce:** `ls -la '<gitdir>/objects/._90'`

### F-0064 · Garbage in objects/: ._06

- **Category:** hidden · **Severity:** medium · **Confidence:** medium
- **Description:** Unexpected file/directory in the object store.
- **Location:** `.git/objects/._06`
- **Reproduce:** `ls -la '<gitdir>/objects/._06'`

### F-0005 · Commit anomaly (author-after-committer): 041f49886f

- **Category:** commits · **Severity:** low · **Confidence:** medium
- **Description:** author date 2024-03-04T09:00:00-06:00 is after committer date 2024-03-02T10:00:00-06:00
- **Commit:** `041f49886fa3349cd6f40a1db7f40c80226a3021`
- **Object:** `041f49886fa3349cd6f40a1db7f40c80226a3021`
- **Branch:** `main`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git cat-file -p 041f49886fa3349cd6f40a1db7f40c80226a3021`
- **Next step:** Review the commit diff and correlate with reflog/timeline.
- **Limitations:** Timestamps are client-supplied and can be forged; anomalies are indicators, not proof.

### F-0006 · Commit anomaly (author-after-committer): 43be670acd

- **Category:** commits · **Severity:** low · **Confidence:** medium
- **Description:** author date 2024-03-08T09:00:00-06:00 is after committer date 2024-03-05T10:00:00-06:00
- **Commit:** `43be670acdef2ff3681e73a7886e48ac0e2baf12`
- **Object:** `43be670acdef2ff3681e73a7886e48ac0e2baf12`
- **Branch:** `main`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git cat-file -p 43be670acdef2ff3681e73a7886e48ac0e2baf12`
- **Next step:** Review the commit diff and correlate with reflog/timeline.
- **Limitations:** Timestamps are client-supplied and can be forged; anomalies are indicators, not proof.

### F-0007 · Commit anomaly (author-after-committer): b1e6e465d2

- **Category:** commits · **Severity:** low · **Confidence:** medium
- **Description:** author date 2024-03-06T09:00:00-06:00 is after committer date 2024-03-02T10:00:00-06:00
- **Commit:** `b1e6e465d25bb6b1c6eafef0e3ebe68091d0b248`
- **Object:** `b1e6e465d25bb6b1c6eafef0e3ebe68091d0b248`
- **Branch:** `main`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git cat-file -p b1e6e465d25bb6b1c6eafef0e3ebe68091d0b248`
- **Next step:** Review the commit diff and correlate with reflog/timeline.
- **Limitations:** Timestamps are client-supplied and can be forged; anomalies are indicators, not proof.

### F-0014 · Commit anomaly (suspicious-message): 36d61bc13f

- **Category:** commits · **Severity:** low · **Confidence:** low
- **Description:** message: temp creds (do not ship): AWS_SECRET_KEYAKIA...le4k3d... (not the flag)
- **Commit:** `36d61bc13f0fb084ddeb00eb313080be1e018304`
- **Object:** `36d61bc13f0fb084ddeb00eb313080be1e018304`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git show --stat -p --no-ext-diff --no-textconv 36d61bc13f0fb084ddeb00eb313080be1e018304`
- **Next step:** Review the commit diff and correlate with reflog/timeline.
- **Limitations:** Timestamps are client-supplied and can be forged; anomalies are indicators, not proof.

### F-0015 · Commit anomaly (suspicious-message): 64c60908f7

- **Category:** commits · **Severity:** low · **Confidence:** low
- **Description:** message: revert: the machine has no 'snacks' endpoint
- **Commit:** `64c60908f79d9fa312f2e687273b797743cf93c6`
- **Object:** `64c60908f79d9fa312f2e687273b797743cf93c6`
- **Branch:** `main`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git show --stat -p --no-ext-diff --no-textconv 64c60908f79d9fa312f2e687273b797743cf93c6`
- **Next step:** Review the commit diff and correlate with reflog/timeline.
- **Limitations:** Timestamps are client-supplied and can be forged; anomalies are indicators, not proof.

### F-0016 · Commit anomaly (suspicious-message): 7a3487a74e

- **Category:** commits · **Severity:** low · **Confidence:** low
- **Description:** message: remove debug print that spammed the whole office
- **Commit:** `7a3487a74e34fe1e726492ad86e2da777567e378`
- **Object:** `7a3487a74e34fe1e726492ad86e2da777567e378`
- **Branch:** `main`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git show --stat -p --no-ext-diff --no-textconv 7a3487a74e34fe1e726492ad86e2da777567e378`
- **Next step:** Review the commit diff and correlate with reflog/timeline.
- **Limitations:** Timestamps are client-supplied and can be forged; anomalies are indicators, not proof.

### F-0017 · Commit anomaly (suspicious-message): 80fe9e7cfa

- **Category:** commits · **Severity:** low · **Confidence:** low
- **Description:** message: oops left the real flag in here: TUCTF{y0u_f0und_th3_d4ngl1ng_c0mm1t}
- **Commit:** `80fe9e7cfa8326aca34f0513f50f2c23c499531f`
- **Object:** `80fe9e7cfa8326aca34f0513f50f2c23c499531f`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git show --stat -p --no-ext-diff --no-textconv 80fe9e7cfa8326aca34f0513f50f2c23c499531f`
- **Next step:** Review the commit diff and correlate with reflog/timeline.
- **Limitations:** Timestamps are client-supplied and can be forged; anomalies are indicators, not proof.

### F-0018 · Commit anomaly (suspicious-message): 84f16a0100

- **Category:** commits · **Severity:** low · **Confidence:** low
- **Description:** message: old flag from last year: flag{r0t4t3d_2019_r3m3mb3r_0f_s3rv1c3}
- **Commit:** `84f16a010077efb2ff2470e211dc7c193105b410`
- **Object:** `84f16a010077efb2ff2470e211dc7c193105b410`
- **Reproduce:** `git --no-replace-objects -c core.fsmonitor=false -c core.hooksPath=/dev/null --git-dir=/home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy/.git show --stat -p --no-ext-diff --no-textconv 84f16a010077efb2ff2470e211dc7c193105b410`
- **Next step:** Review the commit diff and correlate with reflog/timeline.
- **Limitations:** Timestamps are client-supplied and can be forged; anomalies are indicators, not proof.


## Informational (0)


## Limitations (0)


## General limitations

- Push/pull/force-push evidence is local only unless corroborated by server-side logs or APIs.
- Missing/corrupt objects: some history or file content cannot be reconstructed.

## Investigation steps

1. **Evidence identification** — 1 command(s); file: directory; Evidence type: worktree_repository
2. **Evidence integrity (hash manifest)** — 0 command(s); Hashed 146 evidence file(s) (SHA-256)
3. **Forensic copy & configuration sanitisation** — 1 command(s); Forensic copy created at /home/gautam/CTFs/TUCTF/Forensics/snackbot_analysis_20261205_003640/workspace/evidence_copy; Config keys neutralised in the copy: user.email, user.name; Object format: sha1
4. **Repository metadata** — 6 command(s); HEAD: ref: refs/heads/main  (commit 041f49886fa3349cd6f40a1db7f40c80226a3021); bare=false shallow=False object-format=sha1 ref-storage=files; count-objects: count=29, size=116.00 KiB, in-pack=0, packs=0, size-pack=0 bytes, prune-packable=0, garbage=29, size-garbage=4.62 KiB
5. **Branches & references** — 1 command(s); 1 refs (1 branches incl. remote-tracking); 0 refs carry unique commits
6. **Tags** — 0 command(s); No tags
7. **Remote / push / pull evidence** — 0 command(s); ORIG_HEAD = 36d61bc13f (HEAD before the last reset/merge/rebase/pull); No remote-tracking refs; Reminder: a local repository is NOT a complete record of pushes/pulls/force-pushes.
8. **Object database inventory & reachability** — 7 command(s); 29 objects: reachable blob=8, reachable commit=10, reachable tree=8, unreachable commit=3; fsck: 3 dangling, 3 unreachable (no-reflogs), 0 missing, 70 error line(s)
9. **Content scan of all objects** — 0 command(s); Scanned 29 objects: 2 unique flag candidate(s), 0 secret hit(s)
10. **Commit history analysis** — 8 command(s); 13 commits (10 reachable, 0 reflog-only, 3 unreachable); 1 root commit(s); 0 merge(s); 0 signed
11. **Raw (pure-Python) repository parser** — 0 command(s); Raw parser examined 29 objects; extracted 0 that git could not read (0 damaged)
12. **Deleted file recovery** — 1 command(s); 2 deleted path(s); 2 version(s) written to recovered_files/deleted/
13. **Unreachable object recovery** — 3 command(s); Wrote 3 unreachable/reflog-only object(s) to recovered_objects/
14. **Index (staging area) investigation** — 8 command(s); Index v2 with 5 entries; extensions: TREE (cache tree); 0 staged change(s) vs HEAD; 0 staged blob(s) recovered; working tree: 0 modified, 0 deleted, 0 untracked, 0 ignored
15. **Hidden repository locations** — 0 command(s); .git/COMMIT_EDITMSG: 'temp creds (do not ship): AWS_SECRET_KEYAKIA...le4k3d... (not the flag)'
16. **Working tree file investigation** — 0 command(s); 5 files (0 hidden, 0 untracked, 0 ignored, 0 symlinks, 0 type mismatches, 0 embedded, 0 duplicate groups)
17. **Deep decoding pass (encoded content)** — 0 command(s); Re-decoded 0 encoded-looking object(s) up to 5 layers; 0 new candidate(s)
18. **Historical sensitive data detection** — 2 command(s); 0 raw secret hit(s), 0 unique (values redacted=True); Gitleaks: 0 finding(s) on reachable history (--all)
19. **Timeline** — 0 command(s); 31 events from 2024-03-01T09:00:00-06:00 to 2026-11-28T08:44:04+00:00; File mtimes come from the forensic copy (copy2 preserves mtime); they reflect the acquisition, not necessarily the original system.
20. **CTF flag candidates** — 0 command(s); 2 unique flag candidate(s)
21. **Post-analysis integrity verification** — 0 command(s); Evidence UNCHANGED (146 files re-hashed)
