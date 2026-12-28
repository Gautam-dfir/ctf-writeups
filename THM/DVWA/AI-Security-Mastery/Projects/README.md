# Portfolio Projects

Six projects; each builds on the previous ones and becomes a public GitHub repository in **your** account. Together they show an employer the full arc: *build ML → build LLM apps → attack models → test LLM apps at scale → break and fix agents → run a professional engagement.*

| # | Project | Weeks | Core skills demonstrated | Status in this repo |
|---|---|---|---|---|
| P1 | [Phishing-URL classifier from scratch + evasion probe](Project-01-ML-From-Scratch/README.md) | 4 (D19–D24) | NumPy ML, evaluation under base rates, problem-space evasion | ✅ spec + reference code + tests |
| P2 | [Local LLM + RAG assistant with trust boundaries](Project-02-Local-LLM-RAG.md) | 5–8 (D43–D48) | Transformers in practice, Ollama, embeddings, vector DB, RAG evaluation | ✅ spec · code in Batch 2 |
| P3 | [Adversarial ML lab](Project-03-Adversarial-ML-Lab.md) | 9–12 (D67–D72) | Evasion, robust training, poisoning/backdoors, privacy & extraction | ✅ spec · code in Batch 3 |
| P4 | [LLM security testing toolkit](Project-04-LLM-Security-Toolkit.md) | 13–16 (D91–D96) | Injection/jailbreak testing methodology, garak/promptfoo/PyRIT, statistics | ✅ spec · code in Batch 4 |
| P5 | [Vulnerable → hardened agent (MCP + RAG + memory)](Project-05-Vulnerable-Agent-MCP-RAG.md) | 17–20 (D97–D120) | Agent/MCP/RAG attacks, secure design patterns, retesting | ✅ spec · code in Batch 5 |
| P6 | [Capstone: AI red-team engagement + research note](Project-06-Capstone-Red-Team.md) | 21–24 + R2 | Scoping, ATLAS mapping, CVSS/AIVSS, reporting, disclosure | ✅ spec · templates in Batch 6 |

## Common requirements (all projects)
1. **Authorized targets only.** Your own code, local models, or platforms whose terms allow the testing. Never point tooling at third-party systems outside a written scope.
2. **Reproducible:** pinned dependencies (`uv pip compile` or `requirements.txt` with versions), fixed seeds, one command to reproduce headline results.
3. **Honest evaluation:** report variance (seeds/attempts), negative results, and threats to validity.
4. **Safe artifacts:** no real secrets (use canaries like `CANARY-7f3a…`); malicious artifacts are inert and clearly labelled; no harmful content generation beyond what the test needs (use benign canary goals).
5. **Documentation:** README (template in each spec), `docs/threat-model.md`, `docs/design-decisions.md`, `docs/results.md`.
6. **Scoring:** each project has a /100 rubric; "Proficient" ≥ 70 is the gate. Record scores in `Progress-Tracker.xlsx` → *Projects*.

## Portfolio presentation (Month 6)
Pin P4, P5 and P6 on your GitHub profile. Write one blog-style post per project (the README TL;DR is the seed). Link the posts from a single portfolio page.
