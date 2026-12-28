# Month 4: LLM Application Security

> **Build status:** the syllabus below is final; detailed daily lessons (17-section format), labs, quizzes and the monthly exam are produced in **Batch 4** (see [MANIFEST](../MANIFEST.md)).

**Prerequisite:** Gate G3 recommended (G2 strictly required: you need your P2 app and LLM internals) · see [Prerequisites.md](../Prerequisites.md).  
**Project:** [P4](../Projects/Project-04-LLM-Security-Toolkit.md) · **Gate:** G4 LLM app assessor: Month-4 exam, P4 toolkit runs reproducible test suites against a local target

## Weekly outcomes

| Week | Theme | Core outcomes | Labs / platforms | Deliverable |
|---|---|---|---|---|
| 13 | LLM attack surface, prompt injection fundamentals | Trust boundaries in LLM apps; why injection exists; direct/indirect injection; prompt leakage | PortSwigger, Lakera Agent Breaker / Immersive Labs, own vulnerable app | Threat model of your P2 app |
| 14 | Jailbreak mechanisms | Competing objectives / mismatched generalization; GCG; PAIR/TAP; Crescendo; many-shot; multimodal | Local models, HarmBench subset | Jailbreak-mechanism taxonomy with tests |
| 15 | Output handling, excessive agency, disclosure, consumption | LLM05/06/02/10/09 with real exploitation chains | PortSwigger LLM labs (all 4), TryHackMe AI Security path | Lab write-ups ×4 |
| 16 | Evaluation & guardrails | Test design with nondeterminism; garak, promptfoo, PyRIT; guardrail limits; spotlighting/StruQ/SecAlign concepts | garak, promptfoo, PyRIT, **P4** | **P4** LLM security testing toolkit |

## Day-by-day syllabus

**Week 13: Attack surface & prompt injection fundamentals**
- D73 LLM application architectures and trust boundaries; OWASP Top 10 for LLM Applications 2025
- D74 Why prompt injection exists: instructions and data share one channel; instruction hierarchy
- D75 Direct injection & system-prompt leakage; systematic prompt-leak challenge methodology (password-style levels + Lakera Agent Breaker)
- D76 Indirect prompt injection via web, documents, email; PortSwigger indirect-injection lab
- D77 Build your own vulnerable LLM app (local model) as a permanent test target
- D78 Review · Quiz 13 · Challenge: threat model + 10 test cases for your P2 app

**Week 14: Jailbreak mechanisms**
- D79 Competing objectives & mismatched generalization (why safety training fails)
- D80 Optimization-based jailbreaks: GCG, suffix transfer
- D81 Automated black-box jailbreaks: PAIR, TAP, attacker-LLM loops
- D82 Multi-turn and long-context attacks: Crescendo, many-shot
- D83 Multimodal prompt injection: images, audio, OCR channels
- D84 Review · Quiz 14 · Challenge: measure ASR of 3 mechanism classes on a local model

**Week 15: From injection to impact**
- D85 Improper output handling (LLM05): XSS/SQLi/SSRF through model output; PortSwigger lab
- D86 Excessive agency (LLM06) & insecure tool integration; PortSwigger API labs
- D87 Sensitive information disclosure (LLM02): exfil channels (markdown images, links, tool calls)
- D88 Unbounded consumption (LLM10): cost/latency attacks, sponge inputs
- D89 Misinformation (LLM09) as a security risk: package hallucination, liability
- D90 Review · Quiz 15 · Challenge: end-to-end injection → exfil chain on your own app

**Week 16: Evaluation & guardrails**
- D91 LLM security test methodology: nondeterminism, sample sizes, ASR confidence intervals
- D92 NVIDIA garak: probes, detectors, generators against a local model
- D93 promptfoo red teaming: plugins, strategies, CI integration
- D94 Microsoft PyRIT: targets, converters, scorers, multi-turn orchestration
- D95 Guardrails and their limits: classifiers, LLM Guard, NeMo Guardrails, spotlighting, StruQ/SecAlign concepts, adaptive attacks
- D96 Month-4 exam · Project 4 delivery

## Where to start before the lessons are published
Use the ⭐ resources tagged for these weeks in the [Resource Library](../Resource-Library/README.md) and the papers for these weeks in the [reading program](../Research-Papers/README.md). Follow the [lab rules of engagement](../Practical-Labs/README.md#lab-rules-of-engagement-read-once-follow-always).
