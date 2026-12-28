# PROJECT PALLETO: THE VANISHING LEDGER
## Case Intake Briefing - Redwood County Digital Forensics Unit

**Case Reference:** RCDFU-2025-1118-GM
**Subject Crew:** "The Grey Meridian" (working designation)
**Classification:** Restricted - Investigative Use Only

---

### 1. Background

Three weeks ago, a coordinated crew executed an operation somewhere in
Redwood County. Field response, witness statements, and the initial
evidence pull all point toward a single location: the **Redwood National
Reserve**, specifically its cash-handling facility.

A digital evidence archive was recovered from a mix of seized devices,
a partially wiped backup volume, an intercepted network capture, salvaged
radio traffic, and financial paperwork tied to the crew's known contacts.
It has been packaged for your review under `player/`.

### 2. Evidence Manifest

| Category | Path | Notes |
|---|---|---|
| Communications | `communications/` | Recovered messages, a carved fragment, and a contact list |
| Surveillance | `surveillance/` | Camera stills, a close detail shot, and a route sketch |
| Audio | `audio/` | Two audio recoveries from radio infrastructure |
| Financial | `financial/` | Transfer confirmation, invoice, and a contractor ledger |
| Network | `network/` | A packet capture pulled from a shared segment |
| Recovered | `recovered/` | A damaged backup archive and unallocated space carving |
| Unknown | `unknown/` | An unclassified container and a still-encrypted artifact |

### 3. Your Task

You are the assigned digital forensics examiner. Your job is to:

1. Perform standard triage on every file in `player/` before trusting any
   single artifact's face value.
2. Establish a reliable timeline. Not every timestamp in this archive was
   generated under the same conditions, and not every document was created
   when its content implies it was.
3. Cross-reference identifiers (people, vehicles, sites, dates) across
   *independent* evidence classes. A claim repeated in one place is not
   corroboration. A claim confirmed by an unrelated source is.
4. Recover what was damaged, disguised, or partially deleted. Nothing in
   this archive is intentionally unrecoverable.
5. Extract every recoverable token related to the crew's operational
   security scheme. There is more than one, and they were not stored
   together.
6. Determine the correct way to combine what you recover. The order is a
   property of the evidence itself, not of the order in which you happened
   to find the files.
7. Use what you reconstruct to unlock the final artifact in `unknown/`.

### 4. Evidence Reliability

Investigators are reminded of standard evidentiary weighting:

1. Independent corroboration outweighs restatement.
2. Metadata consistency matters as much as document content.
3. A timeline contradiction anywhere in a document's provenance calls the
   entire document into question, not just the contradicted field.
4. Consider the *source relationship* between documents - who produced
   them, and for whom.
5. Technical provenance (file structure, container format, embedded
   metadata) is evidence in its own right, independent of what a document
   claims about itself.

Work the case the way you would work any other: methodically, and without
assuming that the most prominent story in the archive is the accurate one.

### 5. Tooling

Standard forensic tooling is assumed to be available on this workstation,
including but not limited to `file`, `exiftool`, `binwalk`, `foremost`,
`7z`, `tshark`, `ffmpeg`/spectrogram viewers, and standard shell utilities
(`strings`, `find`, `grep`, `xxd`).

Good luck, examiner.

*- RCDFU Case Management*
