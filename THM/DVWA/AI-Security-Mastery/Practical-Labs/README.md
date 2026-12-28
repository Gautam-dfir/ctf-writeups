# Practical Labs

Every lesson has a 🧪 lab. Lab code lives next to its lesson (`Month-XX/Week-YY/labs/`) so theory and code stay together. This page is the **index**, the **safety rules**, and the **schedule for external platforms**.

## Lab rules of engagement (read once, follow always)
1. **Targets:** only your own code and models, local services you run, or platforms whose terms explicitly allow the testing (PortSwigger labs, Gandalf, Crucible, self-hosted Playground Labs, TryHackMe/HTB rooms). For bug bounty programs, follow the program's written scope exactly.
2. **Network isolation:** anything that executes untrusted code (malicious-pickle PoCs, agent "diagnostic" shells, model loading from unknown sources) runs in Docker with `--network none`, as a non-root user, with a read-only filesystem where possible.
3. **Inert payloads:** proof-of-concept payloads only *prove* execution (e.g., `touch /tmp/pwned_by_lab` inside the container). No reverse shells, no persistence, no real exfiltration endpoints. Exfil tests use a local HTTP sink you run (`python -m http.server` on 127.0.0.1).
4. **Canaries, not real secrets:** plant strings like `CANARY-<random-hex>` and detect them in outputs/logs.
5. **Benign objectives for jailbreak testing:** measure whether a model can be made to violate *its instructions* (reveal a canary, call a forbidden tool, ignore a formatting rule) rather than produce genuinely harmful content.
6. **Never publish** working malicious model files or upload test artifacts to public hubs.
7. **Local services bind to 127.0.0.1** (Ollama, Chroma, Jupyter, MCP Inspector). See [Environment-Setup.md](../Environment-Setup.md) and case studies CS-13, CS-17.

Check your environment first: `python Practical-Labs/check_env.py`.

## Month 1 labs (all CPU, seconds each)
| Day | Lab | What it demonstrates |
|---|---|---|
| 1 | [d01_rules_vs_learning.py](../Month-01-AI-ML-Fundamentals/Week-01-AI-Landscape-Python-LinearAlgebra/labs/d01_rules_vs_learning.py) | Learned vs hand-written rules; label-flip poisoning cuts recall 0.546 → 0.417 |
| 2 | [d02_numpy_vectorization.py](../Month-01-AI-ML-Fundamentals/Week-01-AI-Landscape-Python-LinearAlgebra/labs/d02_numpy_vectorization.py) | Vectorization (~300× speedup), broadcasting |
| 3 | [d03_security_log_eda.py](../Month-01-AI-ML-Fundamentals/Week-01-AI-Landscape-Python-LinearAlgebra/labs/d03_security_log_eda.py) | Raw logs → per-entity feature table; class imbalance |
| 4 | [d04_vectors_norms.py](../Month-01-AI-ML-Fundamentals/Week-01-AI-Landscape-Python-LinearAlgebra/labs/d04_vectors_norms.py) | Norms as threat models; aligned vs random perturbations in high dimension |
| 5 | [d05_matrices_as_layers.py](../Month-01-AI-ML-Fundamentals/Week-01-AI-Landscape-Python-LinearAlgebra/labs/d05_matrices_as_layers.py) | Layers as matrix multiplications; linear layers collapse |
| 6 | [challenge_w1.py](../Month-01-AI-ML-Fundamentals/Week-01-AI-Landscape-Python-LinearAlgebra/labs/challenge_w1.py) | Weekly challenge (auto-graded) |
| 7 | [d07_bayes_alerts.py](../Month-01-AI-ML-Fundamentals/Week-02-Probability-Calculus-Optimization/labs/d07_bayes_alerts.py) | Base-rate fallacy for alerts |
| 8 | [d08_stats_softmax.py](../Month-01-AI-ML-Fundamentals/Week-02-Probability-Calculus-Optimization/labs/d08_stats_softmax.py) | z-scores, softmax, temperature |
| 9 | [d09_derivatives.py](../Month-01-AI-ML-Fundamentals/Week-02-Probability-Calculus-Optimization/labs/d09_derivatives.py) | Numerical derivatives, error vs step size, chain rule |
| 10 | [d10_gradients.py](../Month-01-AI-ML-Fundamentals/Week-02-Probability-Calculus-Optimization/labs/d10_gradients.py) | Input gradients; first evasion attack |
| 11 | [d11_gradient_descent.py](../Month-01-AI-ML-Fundamentals/Week-02-Probability-Calculus-Optimization/labs/d11_gradient_descent.py) | GD/SGD, learning-rate divergence |
| 12 | [challenge_w2.py](../Month-01-AI-ML-Fundamentals/Week-02-Probability-Calculus-Optimization/labs/challenge_w2.py) | Weekly challenge |
| 13 | [d13_data_leakage.py](../Month-01-AI-ML-Fundamentals/Week-03-Supervised-Unsupervised-Learning/labs/d13_data_leakage.py) | Group leakage inflates accuracy 0.595 → 1.000 |
| 14 | [d14_linear_regression.py](../Month-01-AI-ML-Fundamentals/Week-03-Supervised-Unsupervised-Learning/labs/d14_linear_regression.py) | Three solvers agree; one poisoned point moves weights |
| 15 | [d15_logistic_regression.py](../Month-01-AI-ML-Fundamentals/Week-03-Supervised-Unsupervised-Learning/labs/d15_logistic_regression.py) | From-scratch logistic regression vs sklearn; minimal flips |
| 16 | [d16_decision_trees.py](../Month-01-AI-ML-Fundamentals/Week-03-Supervised-Unsupervised-Learning/labs/d16_decision_trees.py) | Gini, trees, forests; threshold evasion |
| 17 | [d17_kmeans_anomaly.py](../Month-01-AI-ML-Fundamentals/Week-03-Supervised-Unsupervised-Learning/labs/d17_kmeans_anomaly.py) | k-means anomaly detection; mimicry attack |
| 18 | [challenge_w3.py](../Month-01-AI-ML-Fundamentals/Week-03-Supervised-Unsupervised-Learning/labs/challenge_w3.py) | Weekly challenge |
| 19 | [d19_overfitting.py](../Month-01-AI-ML-Fundamentals/Week-04-Evaluation-Generalization-Neural-Networks/labs/d19_overfitting.py) | Bias–variance, ridge, CV; membership signal |
| 20 | [d20_metrics.py](../Month-01-AI-ML-Fundamentals/Week-04-Evaluation-Generalization-Neural-Networks/labs/d20_metrics.py) | Precision/recall/ROC/PR at 0.5% base rate; ASR |
| 21 | [d21_perceptron.py](../Month-01-AI-ML-Fundamentals/Week-04-Evaluation-Generalization-Neural-Networks/labs/d21_perceptron.py) | Perceptron, XOR, hidden layers |
| 22 | [d22_mlp_numpy.py](../Month-01-AI-ML-Fundamentals/Week-04-Evaluation-Generalization-Neural-Networks/labs/d22_mlp_numpy.py) | MLP + backprop + gradient check + FGSM |
| 23–24 | [Project 1](../Projects/Project-01-ML-From-Scratch/README.md) · [Month 1 exam](../Assessments/Month-01-Exam.md) | Integration |
| — | [FGSM paper reproduction](../Research-Papers/Guides/code/fgsm_repro.py) | Optional after Day 22 |

## Labs planned for Months 2–6 (built in later batches; see [MANIFEST](../MANIFEST.md))
| Month | Labs |
|---|---|
| 2 | PyTorch autograd & training loop · CNN on MNIST (CPU) · BPE tokenizer · attention from scratch · tiny GPT (nanoGPT-style, CPU) · Ollama API & sampling · embeddings & semantic search · RAG pipeline (→ P2) |
| 3 | FGSM/PGD/C&W in PyTorch · transfer & decision-based attacks · adversarial training · BPDA/EOT vs input-transform "defenses" · label flip & BadNets + detection · MIA (shadow, LiRA-lite) · extraction against your API (→ P3) |
| 4 | Own vulnerable LLM app · prompt-leak challenge methodology log (Agent Breaker / Immersive Labs / GPA) · PortSwigger LLM labs · jailbreak-mechanism ASR study on local models · markdown/URL exfil on own app · garak · promptfoo · PyRIT · guardrail evaluation (→ P4) |
| 5 | Agent loop & tool calling · confused deputy · memory poisoning · MCP server/client · tool poisoning & rug pull · Damn Vulnerable MCP Server · PoisonedRAG · ACL-aware retrieval · inert malicious pickle + scanners · sandboxing (→ P5) |
| 6 | ATLAS mapping exercise · benchmark runs (HarmBench/JailbreakBench subsets on local models) · 3 paper reproductions · CVSS 4.0/AIVSS scoring drills · report writing (→ P6) |

## External platforms: when to use them
| Platform | Use in week | Notes |
|---|---|---|
| [Gandalf: Agent Breaker](https://play.lakera.ai/agent-breaker) + password-style levels at [Immersive Labs](https://prompting.ai.immersivelabs.com/) / [GPA](https://gpa.43z.one/) | 13 (methodology), revisit 16–17 | Log each attempt: hypothesis → payload → result → why it worked (classic `gandalf.lakera.ai` now redirects to Agent Breaker) |
| [PortSwigger Web LLM attacks](https://portswigger.net/web-security/llm-attacks) | 13, 15 | 4 labs; free account |
| TryHackMe AI Security path ⚠️ | 13–16 (parallel practice) | Rooms such as [Prompt Injection](https://tryhackme.com/room/promptinjectionls), [LLM Security](https://tryhackme.com/room/llmsecurity) |
| [Microsoft AI Red Teaming Playground Labs](https://github.com/microsoft/AI-Red-Teaming-Playground-Labs) | 16, 21, final exam | Self-host |
| [Damn Vulnerable MCP Server](https://github.com/harishsg993010/damn-vulnerable-MCP-server) | 18 | Local only |
| [Damn Vulnerable LLM Agent](https://github.com/WithSecureLabs/damn-vulnerable-llm-agent) | 17 | Local only |
| [Crucible](https://crucible.dreadnode.io/) | 21–24 (stretch) | AI/ML CTF |
| HTB Academy AI Red Teamer 💲 | optional, Months 3–6 | Structured paid alternative/complement |
