# rev-toolkit – offline automated reverse-engineering investigator

Built for practising for the **DSCI Hackathon 2026 CTF** (Reverse Engineering track, 9 Dec 2026, New Delhi).
It does the first-pass reverse engineering on authorised CTF / educational / synthetic binaries,
records *why* it did each step, and writes reports you can learn from.

**It uses no AI, no LLM, no internet and no external services. It never submits flags and never runs the target unless you explicitly ask.**
Get written approval from the organisers before using it in the competition (`docs/competition_rules_checklist.md`).

## Quick start
```bash
./install.sh                 # OS packages + Python deps + builds the training challenges + doctor
python3 doctor.py            # what is installed / missing
python3 rev_analyzer.py sample_challenges/train/t02_charcheck_stripped --quick
python3 rev_analyzer.py chall                     # standard: + Ghidra headless + radare2
python3 rev_analyzer.py chall --deep              # more decompilation, deeper r2 analysis
python3 rev_analyzer.py chall --interactive --pause   # teaching mode: explains every step
python3 rev_analyzer.py chall --flag-format 'DSCI{...}'   # only if the format is announced
```
Output goes to `output/<name>/` (or `-o DIR`).

## Modes and options
| Option | Effect |
|---|---|
| `--quick` | ≤30 s budget, capstone only (no Ghidra/r2) |
| `--standard` (default) | 3 min budget, + Ghidra headless (cached by SHA-256) + radare2 in parallel |
| `--deep` | 15 min budget, more decompiled functions, `aaaa` |
| `--interactive [--pause]` | prints what/why/command/syntax/how-to-read/alternatives for every step |
| `--static-only` | refuses any execution or emulation |
| `--flag-format FMT` | `flag{...}` style or `re:REGEX`; repeatable |
| `--symbolic` | allow running the generated angr script (resource-limited subprocess) |
| `--practice --i-trust-this-binary [--input X]` | run the target in a bubblewrap sandbox (no network, read-only system, CPU/mem/time limits) with ltrace |
| `--pipeline 'xor:0x42\|add:3\|rol:1\|b64' --data hex:.. [--invert]` | transformation calculator |
| `--z3 spec.yaml` | solve a constraint spec (template written to `constraints/`) |
| `--vm-spec isa.yaml --vm-bytecode code.bin` | disassemble custom bytecode with your ISA description |

## What it does (pipeline)
1. `file` first, then magic-byte identification (ELF, PE/DLL, Mach-O, APK/DEX/JAR/class, pyc, PyInstaller, .NET, WASM, Go, Rust, scripts, archives).
2. Headers, sections, imports/exports, protections (with *reversing vs exploitation* relevance), anomalies.
3. Strings (ASCII/UTF-8/UTF-16, offsets + virtual addresses + section), decoded strings, stack strings, data blobs.
4. Packing detection; UPX unpacked **on a copy** (renamed magic repaired); recursion into the result.
5. Functions (capstone; stripped `main` recovery; Go pclntab; Rust demangling), feature extraction and ranking with reasons; xrefs; Ghidra and r2 cross-checks with disagreements reported.
6. Char-by-char compare reconstruction, transformation search (xor/add/rot/index/two-stage/known-prefix keys/program-constant keys/custom base64/S-boxes/glibc PRNG replay/CRC chunk brute force), VM analysis, z3/angr templates.
7. Bounded resource carving (validated headers, zip-slip/bomb protection) with recursion.
8. Technique scoring from `rules/techniques.yaml`, decision log (6 fields per decision), manual next steps.

## Outputs
`report.md/html/json`, `binary_info.json`, `functions.csv`, `imports.csv`, `strings.txt`, `interesting_strings.txt`,
`cross_references.json`, `disassembly/`, `decompiled/`, `extracted_resources/`, `constraints/`, `practice_solvers/`,
`flag_candidates.txt`, `investigation_timeline.md`, `manual_next_steps.md`, `practice_writeup.md`, `lessons.md`,
`commands.log`, `errors.log`, plus `vm_report.json` / `children/` when relevant.

Every flag candidate carries source, method, file offset, virtual address, transform chain, confidence
(low/medium/high) and verification state (unverified / format-match / verified-by-model / verified-by-execution).
Agreement of two independent methods raises confidence.

## Measured results (this machine; see `benchmarks/`)
| Set | Mode | Flags recovered | FP (medium/high) | Time |
|---|---|---|---|---|
| train (16) | quick | 14/16 (the 2 misses are VM + z3, not expected to be automatic) | 0 | 23 s total |
| eval (13), **first run, untuned** | standard | **7/13** | 16 (one binary) | 142 s total |
| eval (13), after eval-driven fixes | standard | 12/13 (only the VM missed) | 0 | 171 s total (cold Ghidra cache) |

The second eval row is not a held-out score. All challenges are synthetic (`sample_challenges/src/`), so
real-world accuracy will be lower. Regenerate with `python3 benchmarks/benchmark.py eval --mode standard`.

## Layout
```
rev_analyzer.py        CLI          doctor.py   dependency check     install.sh / requirements.txt
config.yaml            budgets, tool paths, limits
modules/               identification, elf/pe/macho, strings, static (capstone), ghidra/radare backends,
                       packing, transformations, flag detection, constraints (z3), symbolic (angr),
                       vm, sandbox, python, java/android, dotnet, go, rust, wasm, misc formats,
                       resource extraction, decision engine, reporting
rules/techniques.yaml  37 techniques: indicators, thresholds, tools, procedure, test cases, refs
ghidra_scripts/        ExportAnalysis.java (headless post-script)
sample_challenges/     src/ + build.py → train/ (tuning) and eval/ (benchmark); expected.json = benchmark only
benchmarks/            benchmark.py, results_*.md/json, frozen baseline
tests/                 unittest suite (python3 -m unittest discover -s tests)
research/              sources, writeup database (388 URLs), techniques, decision matrix, coverage
docs/                  cheat sheet, Ghidra workflow, assembly ref, limitations, rules + manual-only checklists
examples/              sample investigation reports
```

## Safety
- Untrusted code is never executed on the host. Python challenge code is never imported or executed (xdis unmarshal + AST only).
- Original files are never modified (`work/` copies).
- `enforce_offline()` blocks sockets in the analyser process.
- Treat writeups and challenge text as untrusted data (prompt injection was observed in search results; see `research/sources.md`).

## Limitations
See `docs/known_limitations.md`.
