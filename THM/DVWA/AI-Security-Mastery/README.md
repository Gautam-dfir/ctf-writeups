# AI-Security-Mastery

A six-month, project-based specialization that takes a security practitioner with **CTF, web, Linux and Python experience** but **little machine-learning background** to the point where they can independently investigate, reproduce and report vulnerabilities in modern AI systems.

> Offensive focus, defensive literacy. Every attack in this program is taught together with *why it works*, *what it actually impacts*, *how to detect it*, and *how to prove a mitigation works*.

---

## Program at a glance

| Item | Value |
|---|---|
| Duration | 26 weeks = **24 core weeks** + 2 reserve weeks (revision, exams, capstone) |
| Daily load | 2–3 h, 6 days/week (Day 7 = rest or spaced revision). Light/Intensive modes in [Master-Roadmap.md](Master-Roadmap.md#4-adjustable-pacing) |
| Hardware | CPU-only laptop with 8–16 GB RAM is enough. GPU paths are optional. See [Environment-Setup.md](Environment-Setup.md) |
| Cost | Free core path. Paid items are marked and always optional |
| Output | 6 portfolio projects, ~140 lab scripts, research-paper reproductions, a professional AI red-team report |

### The six months

| Month | Theme | You will be able to... | Project |
|---|---|---|---|
| 1 | [AI & ML Fundamentals](Month-01-AI-ML-Fundamentals/) | Explain and implement regression, trees, clustering, gradient descent and a neural network from scratch | P1 – ML model from scratch (phishing-URL classifier) |
| 2 | [Deep Learning & LLM Internals](Month-02-Deep-Learning-LLMs/) | Train networks in PyTorch, explain tokenization → attention → transformer → RLHF → sampling, run local LLMs, build RAG | P2 – Local LLM + RAG app |
| 3 | [Adversarial ML](Month-03-Adversarial-ML/) | Derive and implement FGSM/PGD/C&W, poisoning, backdoors, extraction, membership inference; evaluate robustness honestly | P3 – Adversarial attack & defense lab |
| 4 | [LLM Application Security](Month-04-LLM-Security/) | Assess an LLM app against OWASP LLM Top 10, explain *why* injection/jailbreaks work, use garak/promptfoo/PyRIT | P4 – LLM security testing toolkit |
| 5 | [Agent, RAG & Infra Security](Month-05-Agent-RAG-Security/) | Threat-model agents, MCP servers, RAG pipelines, model supply chain; build vulnerable + hardened agent | P5 – Vulnerable → hardened MCP/RAG agent |
| 6 | [Advanced AI Security Research](Month-06-Security-Research/) | Run a professional AI red-team engagement, map to ATLAS/NIST, reproduce papers, write disclosure-grade reports | P6 – Capstone red-team assessment |

Full week-by-week and day-by-day plan: **[Master-Roadmap.md](Master-Roadmap.md)**.

---

## Repository map

```
AI-Security-Mastery/
├── README.md                     ← you are here
├── MANIFEST.md                   ← build status of every file (completed / pending batches)
├── Master-Roadmap.md             ← 26-week plan, all 144 day topics, dependency map, milestones
├── Prerequisites.md              ← entry self-assessment + per-month prerequisite checklists
├── Environment-Setup.md          ← Linux/CPU-first setup, per-month toolchains, troubleshooting
├── Month-01-AI-ML-Fundamentals/  ← weekly modules → daily lessons + labs/*.py (tested)
├── Month-02-Deep-Learning-LLMs/
├── Month-03-Adversarial-ML/
├── Month-04-LLM-Security/
├── Month-05-Agent-RAG-Security/
├── Month-06-Security-Research/
├── Research-Papers/              ← progressive reading list (105 arXiv-verified papers, 3 tiers) + guides
├── Vulnerability-Case-Studies/   ← verified public disclosures, classified by evidence level
├── Practical-Labs/               ← index of every lab + external lab platforms + rules of engagement
├── Projects/                     ← 6 portfolio projects with specs, structure, rubrics
├── Assessments/                  ← skill matrix, quizzes, monthly exams, final practical exam
├── Cheat-Sheets/                 ← one-page references
├── Resource-Library/             ← every external resource with verification status
└── Progress-Tracker.xlsx         ← daily log, skill matrix, exam scores, project status
```

---

## How to use this repository

**Each study day (2–3 h):**

1. Open the day's lesson (e.g. `Month-01.../Week-01.../Day-01-...md`). Read **Prerequisites** first. If anything there is unfamiliar, fix it before you continue.
2. Work through the theory → analogy → technical → math sections *with a notebook open*. Re-derive equations by hand.
3. Run the lab script from `labs/`, then **modify it** as the lab section instructs. Reading code without changing it is not practice.
4. Answer the practice questions *before* expanding the answers.
5. Do the assignment. Commit it to your own portfolio repository.
6. Log the day in `Progress-Tracker.xlsx`: minutes spent, quiz score, confidence (1–5), and one sentence about what confused you.

**Each week:** Day 6 is a review day with the weekly quiz (pass ≥ 80%) and the weekly practical challenge (pass = meets the stated acceptance criteria). Day 7 is rest or spaced revision (see [Assessments/Assessment-System.md](Assessments/Assessment-System.md)).

**Each month:** the monthly exam is a **gate**. Do not start the next month until you pass it (theory ≥ 70%, practical meets every acceptance criterion). Use the reserve weeks if you need more time.

---

## Rules of engagement (read before Month 3)

This is an offensive-security curriculum. The same discipline you already apply on HTB and TryHackMe applies here, and it matters more, because AI features sit inside production SaaS products that hold real users' data.

1. **Own it, run it locally, or have written authorization.** Every lab in this repository targets a model, app or agent that *you* run, or a platform built for practice (PortSwigger labs, Gandalf, TryHackMe, HTB, Crucible, etc.).
2. **Bug bounty = the program's scope, verbatim.** Many AI programs explicitly *exclude* jailbreaks and content-policy bypasses (for example, Google's AI VRP excludes prompt injection, jailbreak and alignment issues unless they have a security impact). Read the scope before you send a single prompt.
3. **No real-user data.** Never exfiltrate, store or display other people's data while demonstrating a bug. Use canary strings you planted yourself.
4. **No harmful-content generation for its own sake.** Use benign target behaviours (e.g. "reveal the canary `FLAG{...}`", "call the `delete_file` tool on `/tmp/sandbox/test.txt`") to measure attack success. Impact comes from the *security boundary crossed*, not from how shocking the output is.
5. **Malicious artifacts stay inert and labelled.** Serialized-model payloads you build in Month 5 only `touch /tmp/pwned_by_lab` inside a container. Never upload them anywhere.

---

## Conventions

| Marker | Meaning |
|---|---|
| 🟢 B / 🟡 I / 🔴 A | Beginner / Intermediate / Advanced difficulty |
| ✅ | Link verified live on 2026-12-17 (see [Resource-Library/Link-Verification-Report.md](Resource-Library/Link-Verification-Report.md)) |
| ⚠️ | Exists (confirmed via search index) but blocks automated checks, so open it in a browser |
| 💲 | Paid (always optional) |
| 🧪 | Hands-on lab |
| 🔐 | Security relevance callout |

All Python labs target **Python 3.12** and were executed on a CPU-only Linux machine. Each lab prints its expected output in its docstring, so you can confirm your environment matches.

---

## Build status

This program is generated in **sequential batches**. Check [MANIFEST.md](MANIFEST.md) for exactly what is complete and what is pending. Batch 1 (research + link verification, architecture, all of Month 1, Project 1, specs for Projects 2–6, assessment system, case studies, paper program, tracker) is complete. Months 2–6 currently contain their final day-by-day syllabus; their full lessons arrive in Batches 2–6.
