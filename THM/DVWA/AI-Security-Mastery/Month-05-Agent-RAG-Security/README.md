# Month 5: Agent, RAG & Infrastructure Security

> **Build status:** the syllabus below is final; detailed daily lessons (17-section format), labs, quizzes and the monthly exam are produced in **Batch 5** (see [MANIFEST](../MANIFEST.md)).

**Prerequisite:** Gate G4; your P2 RAG app and P4 toolkit · see [Prerequisites.md](../Prerequisites.md).  
**Project:** [P5](../Projects/Project-05-Vulnerable-Agent-MCP-RAG.md) · **Gate:** G5 Agent/RAG/infra assessor: Month-5 exam, P5 vulnerable vs hardened agent with retest evidence

## Weekly outcomes

| Week | Theme | Core outcomes | Labs / platforms | Deliverable |
|---|---|---|---|---|
| 17 | Agents & tool calling | Agent loops (ReAct); function-calling message flow; confused deputy; lethal trifecta; memory poisoning | AgentDojo, own agent | Vulnerable agent v0 |
| 18 | Model Context Protocol security | MCP architecture and auth; tool poisoning/rug pulls/shadowing; MCP implementation CVEs | Damn Vulnerable MCP Server, mcp-scan (snyk/agent-scan) | MCP assessment notes |
| 19 | RAG security | RAG threat model; PoisonedRAG; retrieval manipulation; vector DB multi-tenancy; cross-user leakage | Chroma/FAISS, own RAG | RAG poisoning experiment |
| 20 | AI infra & supply chain | AI API authZ; pickle/torch.load risks; safetensors; model hub threats; serving infra CVEs; sandboxing | picklescan, fickling, ModelScan, **P5** | **P5** vulnerable → hardened agent |

## Day-by-day syllabus

**Week 17: Agents**
- D97 Agent architecture: plan–act–observe loops, ReAct, multi-agent systems
- D98 Function/tool calling mechanics: schemas, tool results re-entering context
- D99 Agent permissions, confused deputy, the lethal trifecta
- D100 Indirect injection through external data; AgentDojo
- D101 Agent memory security: persistent memory poisoning
- D102 Review · Quiz 17 · Challenge: compromise then constrain your agent v0

**Week 18: Model Context Protocol**
- D103 MCP architecture: hosts, clients, servers, transports, tools/resources/prompts
- D104 MCP trust boundaries & authorization (OAuth, token passthrough, session security)
- D105 Tool poisoning, rug pulls, tool shadowing
- D106 MCP implementation vulnerabilities: command injection, unauthenticated local proxies, DNS rebinding
- D107 Lab: Damn Vulnerable MCP Server + MCP scanners
- D108 Review · Quiz 18 · Challenge: write a malicious-but-inert MCP server and a detector

**Week 19: RAG security**
- D109 RAG threat model: ingestion → embedding → retrieval → generation
- D110 Knowledge-base poisoning (PoisonedRAG)
- D111 Retrieval manipulation, hidden text, embedding inversion
- D112 Vector database security: authN/Z, multi-tenancy, metadata filtering, cross-user leakage
- D113 Permission-aware retrieval and mitigation retesting
- D114 Review · Quiz 19 · Challenge: poison, detect, and fix your P2 RAG

**Week 20: Infrastructure & supply chain**
- D115 AI API security: authN/authZ, BOLA in AI endpoints, keys, rate limits
- D116 Model serialization: pickle, `torch.load`, safetensors; inert malicious-pickle PoC + detection
- D117 AI supply chain: model hubs, malicious models, dependency & hallucinated-package risks
- D118 Serving infrastructure (Ollama, Ray, notebooks) and sandbox isolation for code-executing agents
- D119 Secure AI architecture; full-stack threat model; Project 5 hardening
- D120 Month-5 exam · Project 5 delivery

## Where to start before the lessons are published
Use the ⭐ resources tagged for these weeks in the [Resource Library](../Resource-Library/README.md) and the papers for these weeks in the [reading program](../Research-Papers/README.md). Follow the [lab rules of engagement](../Practical-Labs/README.md#lab-rules-of-engagement-read-once-follow-always).
