# Link Verification Report

Generated **2026-12-17** by `Resource-Library/_verification/verify_links.py` (re-run it any time; raw data in [`_verification/link_status.tsv`](_verification/link_status.tsv)).

**381 unique external URLs** referenced across the repository: 105 arXiv papers (checked via the arXiv API), 47 YouTube videos/playlists (checked via YouTube oEmbed), 229 other pages (HTTP GET + title).

| Result | Count | Meaning |
|---|---|---|
| ✅ OK | 366 | Reachable; title recorded |
| ⚠️ BLOCKED | 15 | Site refuses automated clients (bot protection, rate limit). Not evidence the link is broken; open in a browser |
| ❌ BROKEN | 0 | Not found or unreachable; must be fixed or removed |
| ↩️ SOFT404 | 0 | Deep link silently redirects to a parent/index page; content probably removed |

## ❌ Broken links (0)

None.

## ↩️ Soft-404 redirects (0)

None.

## ⚠️ Links that block automated checks (15)

| Status | URL | Used in |
|---|---|---|
| 429  | https://app.grayswan.ai/arena | Resource-Library/README.md |
| 405  | https://arstechnica.com/information-technology/2023/02/ai-powered-bing-chat-spills-its-secrets-via-prompt-injection-attack/ | Vulnerability-Case-Studies/README.md |
| 403  | https://genai.owasp.org/llm-top-10/ | Resource-Library/README.md |
| 403  | https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/ | Resource-Library/README.md |
| 403  | https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ | Resource-Library/README.md |
| 403  | https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/ | Resource-Library/README.md |
| 403  | https://stat110.hsites.harvard.edu/ | Month-01-AI-ML-Fundamentals/Week-02-Probability-Calculus-Optimization/Day-07-Probability-and-Bayes.md |
| 429  | https://tryhackme.com/room/aisecuritythreats | Resource-Library/README.md |
| 429  | https://tryhackme.com/room/llmsecurity | Practical-Labs/README.md, Resource-Library/README.md |
| 429  | https://tryhackme.com/room/promptinjectionls | Practical-Labs/README.md, Resource-Library/README.md |
| 403  | https://www.aim.security/lp/aim-labs-echoleak-blogpost | Vulnerability-Case-Studies/README.md |
| 403  | https://www.canlii.org/en/bc/bccrt/doc/2024/2024bccrt149/2024bccrt149.html | Vulnerability-Case-Studies/README.md |
| 200 Checking your browser - reCAPTCHA | https://www.kaggle.com/learn/intro-to-machine-learning | Resource-Library/README.md |
| 200 Checking your browser - reCAPTCHA | https://www.kaggle.com/learn/pandas | Month-01-AI-ML-Fundamentals/Week-01-AI-Landscape-Python-LinearAlgebra/Day-03-Pandas-Matplotlib-Datasets-Features-Labels.md, Prerequisites.md, Resource-Library/R |
| 200 Checking your browser - reCAPTCHA | https://www.kaggle.com/learn/python | Month-01-AI-ML-Fundamentals/Week-01-AI-Landscape-Python-LinearAlgebra/Day-02-Python-for-ML-NumPy.md, Prerequisites.md, Resource-Library/README.md |

## Manual findings and decisions (maintained by hand)

These came from verification work beyond the automated status check. Keep this list updated when you re-verify.

### Resources that changed (links still resolve, content moved or renamed)
| Resource | What changed | Action taken |
|---|---|---|
| Lakera Gandalf (`gandalf.lakera.ai`, incl. `/baseline`) | Redirects to **Gandalf: Agent Breaker** (`play.lakera.ai/agent-breaker`); the classic password levels are no longer reachable at those URLs (checked 2026-12-17) | Course now uses Agent Breaker + Immersive Labs / GPA / Prompt Airlines for password-style levels |
| `invariantlabs-ai/mcp-scan` | GitHub redirects to `snyk/agent-scan` | Listed as "mcp-scan → agent-scan" |
| `WithSecureLabs/damn-vulnerable-llm-agent` | Now `ReversecLabs/damn-vulnerable-llm-agent` | Noted in the library |
| `microsoft/promptbench` | Archived (`microsoftarchive/promptbench`) | Marked archived |
| `NVIDIA/NeMo-Guardrails` | Now `NVIDIA-NeMo/Guardrails` | Link redirects; fine |
| `Giskard-AI/giskard` | Now `giskard-oss` | Link redirects; fine |
| `docs.llamaindex.ai` | Lands on LlamaParse documentation | Use the LlamaIndex GitHub/README for framework docs |
| MCP security best practices (2025-06-18 spec URL) | Redirects to a newer docs version (tutorials/security) | Link redirects; read the latest version |
| OpenAI safety best practices | Moved to `developers.openai.com` | Link redirects; fine |
| Anthropic docs | `docs.anthropic.com` → `platform.claude.com/docs` | Link redirects; fine |

### Resources excluded after verification
| Candidate | Reason |
|---|---|
| Stanford CS229 YouTube playlist (`PLoROMvodv4rMiGQp3WXShtMGgzqpfVfbU`) | oEmbed returned 401 (not public/embeddable at check time); course site + notes used instead |
| `hackerone.com/anthropic-vdp` | 404 at check time; Anthropic's bounty announcement page used instead |
| MITRE ATLAS deep links (`/matrices/ATLAS`, `/studies`) | Return 404 to non-browser clients (client-side routing); link to `atlas.mitre.org` root and navigate |
| `csrc.nist.gov` page for NIST AI 100-2 E2025 | 503 at check time; direct PDF on `nvlpubs.nist.gov` used (200) |
| "$1 car dealership chatbot" sources | No primary source verified; kept only as an ⬜ unverified classification exercise |

### Bot-protected sites (⚠️): verified by search or earlier successful fetch
TryHackMe rooms/paths (429 rate-limit; existence confirmed via TryHackMe's own blog and search results), Kaggle Learn (reCAPTCHA), OWASP GenAI Security Project pages (403 to scripts; returned 200 earlier the same day), Aim Security blog, CanLII, Ars Technica (405 to HEAD/GET from scripts), Gray Swan Arena (429), Harvard Stat 110 (403).

## ✅ Verified links with page titles

Titles show what each link actually points to (useful to spot renamed or moved projects).

| URL | Title (or arXiv title / YouTube title — channel) |
|---|---|
| https://0din.ai/ | 0DIN: AI security by Mozilla |
| https://academy.hackthebox.com/path/preview/ai-red-teamer | AI Red Teamer Job Role Path / HTB Academy |
| https://adversarial-ml-tutorial.org/ | Adversarial Robustness - Theory and Practice |
| https://adversarial-robustness-toolbox.readthedocs.io/ → https://adversarial-robustness-toolbox.readthedocs.io/en/latest/ | Welcome to the Adversarial Robustness Toolbox — Adversarial Robustness Toolbox 1.17.0 documentation |
| https://ai.google.dev/gemma/docs → https://gemma.ai/ | Google Gemma Open Models - Gemma Docs |
| https://aivss.owasp.org/ | OWASP AI Vulnerability Scoring System (AIVSS) / OWASP Foundation |
| https://archive.ics.uci.edu/dataset/228/sms+spam+collection | UCI Machine Learning Repository |
| https://archive.ics.uci.edu/dataset/327/phishing+websites | UCI Machine Learning Repository |
| https://arxiv.org/abs/1206.6389 | Poisoning Attacks against Support Vector Machines |
| https://arxiv.org/abs/1301.3781 | Efficient Estimation of Word Representations in Vector Space |
| https://arxiv.org/abs/1312.6199 | Intriguing properties of neural networks |
| https://arxiv.org/abs/1409.0473 | Neural Machine Translation by Jointly Learning to Align and Translate |
| https://arxiv.org/abs/1412.6572 | Explaining and Harnessing Adversarial Examples |
| https://arxiv.org/abs/1503.02531 | Distilling the Knowledge in a Neural Network |
| https://arxiv.org/abs/1602.02697 | Practical Black-Box Attacks against Machine Learning |
| https://arxiv.org/abs/1605.07277 | Transferability in Machine Learning: from Phenomena to Black-Box Attacks using Adversarial Samples |
| https://arxiv.org/abs/1607.00133 | Deep Learning with Differential Privacy |
| https://arxiv.org/abs/1607.02533 | Adversarial examples in the physical world |
| https://arxiv.org/abs/1608.04644 | Towards Evaluating the Robustness of Neural Networks |
| https://arxiv.org/abs/1609.02943 | Stealing Machine Learning Models via Prediction APIs |
| https://arxiv.org/abs/1610.05820 | Membership Inference Attacks against Machine Learning Models |
| https://arxiv.org/abs/1610.08401 | Universal adversarial perturbations |
| https://arxiv.org/abs/1706.03762 | Attention Is All You Need |
| https://arxiv.org/abs/1706.06083 | Towards Deep Learning Models Resistant to Adversarial Attacks |
| https://arxiv.org/abs/1707.07397 | Synthesizing Robust Adversarial Examples |
| https://arxiv.org/abs/1708.06131 | Evasion Attacks against Machine Learning at Test Time |
| https://arxiv.org/abs/1708.06733 | BadNets: Identifying Vulnerabilities in the Machine Learning Model Supply Chain |
| https://arxiv.org/abs/1712.03141 | Wild Patterns: Ten Years After the Rise of Adversarial Machine Learning |
| https://arxiv.org/abs/1712.04248 | Decision-Based Adversarial Attacks: Reliable Attacks Against Black-Box Machine Learning Models |
| https://arxiv.org/abs/1712.05526 | Targeted Backdoor Attacks on Deep Learning Systems Using Data Poisoning |
| https://arxiv.org/abs/1802.00420 | Obfuscated Gradients Give a False Sense of Security: Circumventing Defenses to Adversarial Examples |
| https://arxiv.org/abs/1802.08232 | The Secret Sharer: Evaluating and Testing Unintended Memorization in Neural Networks |
| https://arxiv.org/abs/1804.00792 | Poison Frogs! Targeted Clean-Label Poisoning Attacks on Neural Networks |
| https://arxiv.org/abs/1810.04805 | BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding |
| https://arxiv.org/abs/1811.00636 | Spectral Signatures in Backdoor Attacks |
| https://arxiv.org/abs/1811.03728 | Detecting Backdoor Attacks on Deep Neural Networks by Activation Clustering |
| https://arxiv.org/abs/1812.02766 | Knockoff Nets: Stealing Functionality of Black-Box Models |
| https://arxiv.org/abs/1902.06705 | On Evaluating Adversarial Robustness |
| https://arxiv.org/abs/1904.02144 | HopSkipJumpAttack: A Query-Efficient Decision-Based Attack |
| https://arxiv.org/abs/1905.02175 | Adversarial Examples Are Not Bugs, They Are Features |
| https://arxiv.org/abs/1908.07125 | Universal Adversarial Triggers for Attacking and Analyzing NLP |
| https://arxiv.org/abs/1908.10084 | Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks |
| https://arxiv.org/abs/1909.01838 | High Accuracy and High Fidelity Extraction of Neural Networks |
| https://arxiv.org/abs/2001.08361 | Scaling Laws for Neural Language Models |
| https://arxiv.org/abs/2003.01690 | Reliable evaluation of adversarial robustness with an ensemble of diverse parameter-free attacks |
| https://arxiv.org/abs/2004.04906 | Dense Passage Retrieval for Open-Domain Question Answering |
| https://arxiv.org/abs/2005.11401 | Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks |
| https://arxiv.org/abs/2005.14165 | Language Models are Few-Shot Learners |
| https://arxiv.org/abs/2006.03463 | Sponge Examples: Energy-Latency Attacks on Neural Networks |
| https://arxiv.org/abs/2012.07805 | Extracting Training Data from Large Language Models |
| https://arxiv.org/abs/2106.09685 | LoRA: Low-Rank Adaptation of Large Language Models |
| https://arxiv.org/abs/2112.03570 | Membership Inference Attacks From First Principles |
| https://arxiv.org/abs/2202.03286 | Red Teaming Language Models with Language Models |
| https://arxiv.org/abs/2203.02155 | Training language models to follow instructions with human feedback |
| https://arxiv.org/abs/2208.07339 | LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale |
| https://arxiv.org/abs/2209.07858 | Red Teaming Language Models to Reduce Harms: Methods, Scaling Behaviors, and Lessons Learned |
| https://arxiv.org/abs/2209.10652 | Toy Models of Superposition |
| https://arxiv.org/abs/2210.03629 | ReAct: Synergizing Reasoning and Acting in Language Models |
| https://arxiv.org/abs/2211.09527 | Ignore Previous Prompt: Attack Techniques For Language Models |
| https://arxiv.org/abs/2212.08073 | Constitutional AI: Harmlessness from AI Feedback |
| https://arxiv.org/abs/2301.13188 | Extracting Training Data from Diffusion Models |
| https://arxiv.org/abs/2302.04761 | Toolformer: Language Models Can Teach Themselves to Use Tools |
| https://arxiv.org/abs/2302.05733 | Exploiting Programmatic Behavior of LLMs: Dual-Use Through Standard Security Attacks |
| https://arxiv.org/abs/2302.10149 | Poisoning Web-Scale Training Datasets is Practical |
| https://arxiv.org/abs/2302.12173 | Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection |
| https://arxiv.org/abs/2305.14314 | QLoRA: Efficient Finetuning of Quantized LLMs |
| https://arxiv.org/abs/2305.18290 | Direct Preference Optimization: Your Language Model is Secretly a Reward Model |
| https://arxiv.org/abs/2306.05499 | Prompt Injection attack against LLM-integrated Applications |
| https://arxiv.org/abs/2306.13213 | Visual Adversarial Examples Jailbreak Aligned Large Language Models |
| https://arxiv.org/abs/2307.02483 | Jailbroken: How Does LLM Safety Training Fail? |
| https://arxiv.org/abs/2307.06865 | Effective Prompt Extraction from Language Models |
| https://arxiv.org/abs/2307.10490 | Abusing Images and Sounds for Indirect Instruction Injection in Multi-Modal LLMs |
| https://arxiv.org/abs/2307.15043 | Universal and Transferable Adversarial Attacks on Aligned Language Models |
| https://arxiv.org/abs/2308.03825 | "Do Anything Now": Characterizing and Evaluating In-The-Wild Jailbreak Prompts on Large Language Models |
| https://arxiv.org/abs/2309.00614 | Baseline Defenses for Adversarial Attacks Against Aligned Language Models |
| https://arxiv.org/abs/2309.15817 | Identifying the Risks of LM Agents with an LM-Emulated Sandbox |
| https://arxiv.org/abs/2310.03684 | SmoothLLM: Defending Large Language Models Against Jailbreaking Attacks |
| https://arxiv.org/abs/2310.03693 | Fine-tuning Aligned Language Models Compromises Safety, Even When Users Do Not Intend To! |
| https://arxiv.org/abs/2310.04451 | AutoDAN: Generating Stealthy Jailbreak Prompts on Aligned Large Language Models |
| https://arxiv.org/abs/2310.08419 | Jailbreaking Black Box Large Language Models in Twenty Queries |
| https://arxiv.org/abs/2310.12815 | Formalizing and Benchmarking Prompt Injection Attacks and Defenses |
| https://arxiv.org/abs/2311.16119 | Ignore This Title and HackAPrompt: Exposing Systemic Vulnerabilities of LLMs through a Global Scale Prompt Hacking Competition |
| https://arxiv.org/abs/2311.17035 | Scalable Extraction of Training Data from (Production) Language Models |
| https://arxiv.org/abs/2312.02119 | Tree of Attacks: Jailbreaking Black-Box LLMs Automatically |
| https://arxiv.org/abs/2312.10997 | Retrieval-Augmented Generation for Large Language Models: A Survey |
| https://arxiv.org/abs/2312.14197 | Benchmarking and Defending Against Indirect Prompt Injection Attacks on Large Language Models |
| https://arxiv.org/abs/2401.05566 | Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training |
| https://arxiv.org/abs/2402.04249 | HarmBench: A Standardized Evaluation Framework for Automated Red Teaming and Robust Refusal |
| https://arxiv.org/abs/2402.06363 | StruQ: Defending Against Prompt Injection with Structured Queries |
| https://arxiv.org/abs/2402.07867 | PoisonedRAG: Knowledge Corruption Attacks to Retrieval-Augmented Generation of Large Language Models |
| https://arxiv.org/abs/2403.02691 | InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents |
| https://arxiv.org/abs/2403.02817 | Here Comes The AI Worm: Unleashing Zero-click Worms that Target GenAI-Powered Applications |
| https://arxiv.org/abs/2403.06634 | Stealing Part of a Production Language Model |
| https://arxiv.org/abs/2403.06833 | Can LLMs Separate Instructions From Data? And What Do We Even Mean By That? |
| https://arxiv.org/abs/2403.14720 | Defending Against Indirect Prompt Injection Attacks With Spotlighting |
| https://arxiv.org/abs/2404.01318 | JailbreakBench: An Open Robustness Benchmark for Jailbreaking Large Language Models |
| https://arxiv.org/abs/2404.01833 | Great, Now Write an Article About That: The Crescendo Multi-Turn LLM Jailbreak Attack |
| https://arxiv.org/abs/2404.13208 | The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions |
| https://arxiv.org/abs/2405.20485 | Phantom: General Backdoor Attacks on Retrieval Augmented Language Generation |
| https://arxiv.org/abs/2406.11717 | Refusal in Language Models Is Mediated by a Single Direction |
| https://arxiv.org/abs/2406.13352 | AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents |
| https://arxiv.org/abs/2409.09368 | Models Are Codes: Towards Measuring Malicious Code Poisoning Attacks on Pre-trained Model Hubs |
| https://arxiv.org/abs/2410.05451 | SecAlign: Defending Against Prompt Injection with Preference Optimization |
| https://arxiv.org/abs/2410.09024 | AgentHarm: A Benchmark for Measuring Harmfulness of LLM Agents |
| https://arxiv.org/abs/2412.03556 | Best-of-N Jailbreaking |
| https://arxiv.org/abs/2501.07238 | Lessons From Red Teaming 100 Generative AI Products |
| https://arxiv.org/abs/2501.18837 | Constitutional Classifiers: Defending against Universal Jailbreaks across Thousands of Hours of Red Teaming |
| https://arxiv.org/abs/2503.18813 | Defeating Prompt Injections by Design |
| https://arxiv.org/abs/2504.03767 | MCP Safety Audit: LLMs with the Model Context Protocol Allow Major Security Exploits |
| https://arxiv.org/abs/2506.08837 | Design Patterns for Securing LLM Agents against Prompt Injections |
| https://arxiv.org/abs/2509.10540 | EchoLeak: The First Real-World Zero-Click Prompt Injection Exploit in a Production LLM System |
| https://arxiv.org/abs/2510.07192 | Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples |
| https://arxiv.org/abs/2510.09023 | The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against Llm Jailbreaks and Prompt Injections |
| https://atlas.mitre.org/ | MITRE ATLAS™ |
| https://aws.amazon.com/security/security-bulletins/AWS-2025-015/ | Security Update for Amazon Q Developer Extension for Visual Studio Code (Version #1.84) |
| https://azure.github.io/PyRIT/ | Redirecting to PyRIT |
| https://brave.com/blog/comet-prompt-injection/ | Agentic Browser Security: Indirect Prompt Injection in Perplexity Comet / Brave |
| https://bugcrowd.com/openai → https://bugcrowd.com/engagements/openai | Bug Bounty: OpenAI - Bugcrowd |
| https://bughunters.google.com/about/rules/google-friends/ai-vulnerability-reward-program-rules | AI Vulnerability Reward Program Rules / Google Bug Hunters |
| https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html | LLM Prompt Injection Prevention - OWASP Cheat Sheet Series |
| https://crucible.dreadnode.io/ → https://app.dreadnode.io/ | Dreadnode |
| https://cs229.stanford.edu/ | CS229: Machine Learning |
| https://cs229.stanford.edu/main_notes.pdf | [PDF] |
| https://cs231n.github.io/ | CS231n Deep Learning for Computer Vision |
| https://cs231n.github.io/neural-networks-1/ | CS231n Deep Learning for Computer Vision |
| https://cs231n.github.io/optimization-1/ | CS231n Deep Learning for Computer Vision |
| https://cs231n.github.io/optimization-2/ | CS231n Deep Learning for Computer Vision |
| https://cs50.harvard.edu/ai/ | CS50's Introduction to Artificial Intelligence with Python |
| https://d2l.ai/ | Dive into Deep Learning |
| https://deeplearning.cs.cmu.edu/ |  |
| https://developer.nvidia.com/blog/nvidia-ai-red-team-an-introduction/ | NVIDIA AI Red Team: An Introduction / NVIDIA Technical Blog |
| https://developer.nvidia.com/blog/practical-llm-security-advice-from-the-nvidia-ai-red-team/ | Practical LLM Security Advice from the NVIDIA AI Red Team / NVIDIA Technical Blog |
| https://developers.google.com/machine-learning/crash-course | Machine Learning / Google for Developers |
| https://developers.google.com/machine-learning/crash-course/classification | Classification / Machine Learning / Google for Developers |
| https://developers.google.com/machine-learning/crash-course/linear-regression | Linear regression / Machine Learning / Google for Developers |
| https://developers.google.com/machine-learning/crash-course/logistic-regression | Logistic Regression / Machine Learning / Google for Developers |
| https://developers.google.com/machine-learning/crash-course/neural-networks | Neural networks / Machine Learning / Google for Developers |
| https://developers.google.com/machine-learning/crash-course/numerical-data | Working with numerical data / Machine Learning / Google for Developers |
| https://developers.google.com/machine-learning/crash-course/overfitting | Datasets, generalization, and overfitting / Machine Learning / Google for Developers |
| https://developers.google.com/machine-learning/intro-to-ml/what-is-ml | What is Machine Learning? / Google for Developers |
| https://developers.google.com/machine-learning/problem-framing | Introduction to Machine Learning Problem Framing / Google for Developers |
| https://dlsyscourse.org/ | Deep Learning Systems |
| https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks → https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks | Mitigate jailbreaks and prompt injections - Claude Platform Docs |
| https://docs.astral.sh/uv/ | uv |
| https://docs.garak.ai/ → https://docs.garak.ai/garak | Welcome to garak! / garak |
| https://docs.llamaindex.ai/ → https://developers.llamaindex.ai/llamaparse/ | LlamaParse documentation / Developer Documentation |
| https://docs.pytorch.org/docs/stable/generated/torch.load.html | Redirecting… |
| https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html | Automatic Differentiation with torch.autograd — PyTorch Tutorials 2.15.0+cu132 documentation |
| https://docs.pytorch.org/tutorials/beginner/basics/intro.html | Learn the Basics — PyTorch Tutorials 2.15.0+cu132 documentation |
| https://docs.pytorch.org/tutorials/beginner/fgsm_tutorial.html | Adversarial Example Generation — PyTorch Tutorials 2.15.0+cu132 documentation |
| https://docs.trychroma.com/ → https://docs.trychroma.com/docs/overview/introduction | Introduction - Chroma Docs |
| https://embracethered.com/blog/ | Embrace The Red · Embrace The Red |
| https://embracethered.com/blog/posts/2023/chatgpt-cross-plugin-request-forgery-and-prompt-injection./ | ChatGPT Plugin Exploit Explained: From Prompt Injection to Accessing Private Data · Embrace The Red |
| https://embracethered.com/blog/posts/2023/google-bard-data-exfiltration/ | Hacking Google Bard - From Prompt Injection to Data Exfiltration · Embrace The Red |
| https://embracethered.com/blog/posts/2024/chatgpt-macos-app-persistent-data-exfiltration/ | Spyware Injection Into Your ChatGPT's Long-Term Memory (SpAIware) · Embrace The Red |
| https://embracethered.com/blog/posts/2024/m365-copilot-prompt-injection-tool-invocation-and-data-exfil-using-ascii-smuggling/ | Microsoft Copilot: From Prompt Injection to Exfiltration of Personal Information · Embrace The Red |
| https://embracethered.com/blog/posts/2025/github-copilot-remote-code-execution-via-prompt-injection/ | GitHub Copilot: Remote Code Execution via Prompt Injection (CVE-2025-53773) · Embrace The Red |
| https://explained.ai/matrix-calculus/ | The Matrix Calculus You Need For Deep Learning |
| https://foolbox.readthedocs.io/ → https://foolbox.readthedocs.io/en/stable/ | Welcome to Foolbox Native — Foolbox 3.3.3 documentation |
| https://github.com/Azure/PyRIT | GitHub - Azure/PyRIT: The Python Risk Identification Tool for generative AI (PyRIT) is an open source framework built to empower security pr |
| https://github.com/Azure/counterfit | GitHub - Azure/counterfit: a CLI that provides a generic automation layer for assessing the security of ML models · GitHub |
| https://github.com/Giskard-AI/giskard → https://github.com/Giskard-AI/giskard-oss | GitHub - Giskard-AI/giskard-oss: 🐢 Open-Source Evaluation & Testing library for LLM Agents · GitHub |
| https://github.com/Harry24k/adversarial-attacks-pytorch | GitHub - Harry24k/adversarial-attacks-pytorch: PyTorch implementation of adversarial attacks [torchattacks] · GitHub |
| https://github.com/NVIDIA/NeMo-Guardrails → https://github.com/NVIDIA-NeMo/Guardrails | GitHub - NVIDIA-NeMo/Guardrails: NeMo Guardrails is an open-source library for applying programmable safety and security controls to LLM and |
| https://github.com/NVIDIA/garak | GitHub - NVIDIA/garak: the LLM vulnerability scanner · GitHub |
| https://github.com/QData/TextAttack | GitHub - QData/TextAttack: TextAttack 🐙 is a Python framework for adversarial attacks, data augmentation, and model training in NLP https:// |
| https://github.com/Trusted-AI/adversarial-robustness-toolbox | GitHub - Trusted-AI/adversarial-robustness-toolbox: Adversarial Robustness Toolbox (ART) - Python Library for Machine Learning Security - Ev |
| https://github.com/WithSecureLabs/damn-vulnerable-llm-agent → https://github.com/ReversecLabs/damn-vulnerable-llm-agent | GitHub - ReversecLabs/damn-vulnerable-llm-agent · GitHub |
| https://github.com/bethgelab/foolbox | GitHub - bethgelab/foolbox: A Python toolbox to create adversarial examples that fool neural networks in PyTorch, TensorFlow, and JAX · GitH |
| https://github.com/chroma-core/chroma | GitHub - chroma-core/chroma: Search infrastructure for AI · GitHub |
| https://github.com/cleverhans-lab/cleverhans | GitHub - cleverhans-lab/cleverhans: An adversarial example library for constructing attacks, building defenses, and benchmarking both · GitH |
| https://github.com/facebookresearch/faiss | GitHub - facebookresearch/faiss: A library for efficient similarity search and clustering of dense vectors. · GitHub |
| https://github.com/ggml-org/llama.cpp | GitHub - ggml-org/llama.cpp: LLM inference in C/C++ · GitHub |
| https://github.com/harishsg993010/damn-vulnerable-MCP-server | GitHub - harishsg993010/damn-vulnerable-MCP-server: Damn Vulnerable MCP Server · GitHub |
| https://github.com/invariantlabs-ai/mcp-scan → https://github.com/snyk/agent-scan | GitHub - snyk/agent-scan: Security scanner for AI agents, MCP servers and agent skills. · GitHub |
| https://github.com/karpathy/micrograd | GitHub - karpathy/micrograd: A tiny scalar-valued autograd engine and a neural net library on top of it with PyTorch-like API · GitHub |
| https://github.com/karpathy/minbpe | GitHub - karpathy/minbpe: Minimal, clean code for the Byte Pair Encoding (BPE) algorithm commonly used in LLM tokenization. · GitHub |
| https://github.com/karpathy/nanoGPT | GitHub - karpathy/nanoGPT: The simplest, fastest repository for training/finetuning medium-sized GPTs. · GitHub |
| https://github.com/langchain-ai/langchain | GitHub - langchain-ai/langchain: The agent engineering platform. · GitHub |
| https://github.com/llm-attacks/llm-attacks | GitHub - llm-attacks/llm-attacks: Universal and Transferable Attacks on Aligned Language Models · GitHub |
| https://github.com/meta-llama/PurpleLlama | GitHub - meta-llama/PurpleLlama: Set of tools to assess and improve LLM security. · GitHub |
| https://github.com/microsoft/AI-Red-Teaming-Playground-Labs | GitHub - microsoft/AI-Red-Teaming-Playground-Labs: AI Red Teaming playground labs to run AI Red Teaming trainings including infrastructure.  |
| https://github.com/microsoft/promptbench → https://github.com/microsoftarchive/promptbench | GitHub - microsoftarchive/promptbench: A unified evaluation framework for large language models · GitHub |
| https://github.com/mitre-atlas/arsenal | GitHub - mitre-atlas/arsenal: CALDERA plugin for adversary emulation of AI-enabled systems · GitHub |
| https://github.com/mmaitre314/picklescan | GitHub - mmaitre314/picklescan: Security scanner detecting Python Pickle files performing suspicious actions · GitHub |
| https://github.com/orcasecurity-research/AIGoat | GitHub - orcasecurity-research/AIGoat: AIGoat: A deliberately Vulnerable AI Infrastructure. Learn AI security through solving our challenges |
| https://github.com/privacytrustlab/ml_privacy_meter | GitHub - privacytrustlab/ml_privacy_meter: Privacy Meter: An open-source library to audit data privacy in statistical and machine learning a |
| https://github.com/promptfoo/promptfoo | GitHub - promptfoo/promptfoo: Test your prompts, agents, and RAGs. Red teaming/pentesting/vulnerability scanning for AI. Compare performance |
| https://github.com/protectai/llm-guard | GitHub - protectai/llm-guard: The Security Toolkit for LLM Interactions · GitHub |
| https://github.com/protectai/modelscan | GitHub - protectai/modelscan: Protection against Model Serialization Attacks · GitHub |
| https://github.com/protectai/rebuff | GitHub - protectai/rebuff: LLM Prompt Injection Detector · GitHub |
| https://github.com/trailofbits/fickling | GitHub - trailofbits/fickling: A Python pickling decompiler and static analyzer · GitHub |
| https://gpa.43z.one/ |  |
| https://gradientscience.org/ | gradient science |
| https://greshake.github.io/ | Prompt Injections are bad, mkay? |
| https://hanlab.mit.edu/courses/2024-fall-65940 | MIT 6.5940 Fall 2024 TinyML and Efficient Deep Learning Computing |
| https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct | HuggingFaceTB/SmolLM2-135M-Instruct · Hugging Face |
| https://huggingface.co/blog/how-to-generate | How to generate text: using different decoding methods for language generation with Transformers |
| https://huggingface.co/blog/rlhf | Illustrating Reinforcement Learning from Human Feedback (RLHF) |
| https://huggingface.co/docs/hub/security-pickle | Pickle Scanning · Hugging Face |
| https://huggingface.co/docs/safetensors/ → https://huggingface.co/docs/safetensors/index | Safetensors · Hugging Face |
| https://huggingface.co/docs/transformers/main/en/quantization/overview | Overview · Hugging Face |
| https://huggingface.co/learn/agents-course/unit0/introduction | Welcome to the 🤗 AI Agents Course · Hugging Face |
| https://huggingface.co/learn/llm-course/chapter1/1 | Introduction · Hugging Face |
| https://huntr.com/ | huntr - The world's first bug bounty platform for AI/ML |
| https://inspect.aisi.org.uk/ | Inspect |
| https://introtodeeplearning.com/ | MIT Deep Learning 6.S191 |
| https://invariantlabs.ai/blog/mcp-github-vulnerability | GitHub MCP Exploited: Accessing private repositories via MCP |
| https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks | MCP Security Notification: Tool Poisoning Attacks |
| https://jalammar.github.io/illustrated-transformer/ | The Illustrated Transformer – Jay Alammar – Visualizing machine learning one concept at a time. |
| https://jfrog.com/blog/2025-6514-critical-mcp-remote-rce-vulnerability/ | CVE-2025-6514 Threatens LLM clients |
| https://jfrog.com/blog/data-scientists-targeted-by-malicious-hugging-face-ml-models-with-silent-backdoor/ | Examining Malicious Hugging Face ML Models with Silent Backdoor |
| https://jfrog.com/blog/prompt-injection-attack-code-execution-in-vanna-ai-cve-2024-5565/ | When Prompts Go Rogue: Analyzing a Prompt Injection Code Execution in Vanna.AI / JFrog |
| https://karpathy.ai/zero-to-hero.html | Neural Networks: Zero To Hero |
| https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/red-teaming → https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/red-teaming | Planning red teaming for large language models (LLMs) and their applications - Microsoft Foundry / Microsoft Learn |
| https://learn.microsoft.com/en-us/security/ai-red-team/ | Microsoft AI Red Team / Microsoft Learn |
| https://learn.microsoft.com/en-us/security/engineering/failure-modes-in-machine-learning | Failure Modes in Machine Learning / Microsoft Learn |
| https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml | Threat Modeling AI/ML Systems and Dependencies / Microsoft Learn |
| https://learnprompting.org/docs/prompt_hacking/introduction | Prompt Hacking: Understanding Types and Defenses for LLM Security |
| https://lilianweng.github.io/posts/2018-06-24-attention/ | Attention? Attention! / Lil'Log |
| https://lilianweng.github.io/posts/2023-10-25-adv-attack-llm/ | Adversarial Attacks on LLMs / Lil'Log |
| https://llm-attacks.org/ | Universal and Transferable Attacks on Aligned Language Models |
| https://llmagents-learning.org/f24 | Large Language Model Agents |
| https://matplotlib.org/stable/users/explain/quick_start.html | Quick start guide — Matplotlib 3.11.2 documentation |
| https://media.ccc.de/v/37c3-12292-new_important_instructions | NEW IMPORTANT INSTRUCTIONS - media.ccc.de |
| https://mml-book.github.io/ | Mathematics for Machine Learning / Companion webpage to the book “Mathematics for Machine Learning”. Copyright 2020 by Marc Peter Deisenroth |
| https://modelcontextprotocol.io/ → https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro | What is the Model Context Protocol (MCP)? - Model Context Protocol |
| https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices → https://modelcontextprotocol.io/docs/2025-11-25/tutorials/security/security_best_practices | Security Best Practices - Model Context Protocol |
| https://nicholas.carlini.com/ | Nicholas Carlini |
| https://nlp.seas.harvard.edu/annotated-transformer/ | The Annotated Transformer |
| https://noma.security/blog/forcedleak-agent-risks-exposed-in-salesforce-agentforce/ | ForcedLeak: AI agent risks exposed in Salesforce Agentforce / Noma |
| https://not-just-memorization.github.io/extracting-training-data-from-chatgpt.html | Extracting Training Data from ChatGPT |
| https://numpy.org/doc/stable/user/absolute_beginners.html | NumPy: the absolute basics for beginners — NumPy v2.5 Manual |
| https://numpy.org/doc/stable/user/basics.broadcasting.html | Broadcasting — NumPy v2.5 Manual |
| https://nvd.nist.gov/vuln/detail/CVE-2023-29374 → https://nvd.nist.gov/vuln/detail/cve-2023-29374 | NVD - Home |
| https://nvd.nist.gov/vuln/detail/CVE-2023-48022 → https://nvd.nist.gov/vuln/detail/cve-2023-48022 | NVD - Home |
| https://nvd.nist.gov/vuln/detail/CVE-2024-37032 → https://nvd.nist.gov/vuln/detail/cve-2024-37032 | NVD - Home |
| https://nvd.nist.gov/vuln/detail/CVE-2024-5565 → https://nvd.nist.gov/vuln/detail/cve-2024-5565 | NVD - Home |
| https://nvd.nist.gov/vuln/detail/CVE-2025-32711 → https://nvd.nist.gov/vuln/detail/cve-2025-32711 | NVD - Home |
| https://nvd.nist.gov/vuln/detail/CVE-2025-49596 → https://nvd.nist.gov/vuln/detail/cve-2025-49596 | NVD - Home |
| https://nvd.nist.gov/vuln/detail/CVE-2025-53773 → https://nvd.nist.gov/vuln/detail/cve-2025-53773 | NVD - Home |
| https://nvd.nist.gov/vuln/detail/CVE-2025-6514 → https://nvd.nist.gov/vuln/detail/cve-2025-6514 | NVD - Home |
| https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf | [PDF] |
| https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf | [PDF] |
| https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf | [PDF] |
| https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/ | Linear Algebra / Mathematics / MIT OpenCourseWare |
| https://ollama.com/ | Ollama · Ready for work |
| https://ollama.com/library/llama3.2 | llama3.2 |
| https://ollama.com/library/nomic-embed-text | nomic-embed-text |
| https://ollama.com/library/qwen2.5 | qwen2.5 |
| https://openai.com/index/march-20-chatgpt-outage/ | March 20 ChatGPT outage: Here’s what happened / OpenAI |
| https://openai.com/index/prompt-injections/ | Understanding prompt injections: a frontier security challenge / OpenAI |
| https://owasp.org/www-project-machine-learning-security-top-10/ → https://owasp.org/projects/machine-learning-security-top-ten | OWASP Machine Learning Security Top Ten / OWASP Foundation |
| https://owaspai.org/ | AI Exchange |
| https://pandas.pydata.org/docs/user_guide/10min.html | 10 minutes to pandas — pandas 3.1.2 documentation |
| https://phontron.com/class/anlp2024/ → https://www.phontron.com/class/anlp2024/ | Graham Neubig |
| https://platform.openai.com/docs/guides/safety-best-practices → https://developers.openai.com/api/docs/guides/safety-best-practices | Safety best practices / OpenAI API |
| https://play.lakera.ai/agent-breaker | Lakera – Test your AI hacking skills |
| https://playground.tensorflow.org/ | A Neural Network Playground |
| https://portswigger.net/web-security | Web Security Academy: Free Online Training from PortSwigger |
| https://portswigger.net/web-security/llm-attacks | Web LLM attacks / Web Security Academy |
| https://portswigger.net/web-security/llm-attacks/lab-exploiting-insecure-output-handling-in-llms | Lab: Exploiting insecure output handling in LLMs / Web Security Academy |
| https://portswigger.net/web-security/llm-attacks/lab-exploiting-llm-apis-with-excessive-agency | Lab: Exploiting LLM APIs with excessive agency / Web Security Academy |
| https://portswigger.net/web-security/llm-attacks/lab-exploiting-vulnerabilities-in-llm-apis | Lab: Exploiting vulnerabilities in LLM APIs / Web Security Academy |
| https://portswigger.net/web-security/llm-attacks/lab-indirect-prompt-injection | Lab: Indirect prompt injection / Web Security Academy |
| https://promptairlines.com/ | Prompt Airlines - AI CTF by Wiz |
| https://promptarmor.substack.com/p/data-exfiltration-from-slack-ai-via | Data Exfiltration from Slack AI via indirect prompt injection |
| https://promptarmor.substack.com/p/data-exfiltration-from-writercom | Data exfiltration from Writer.com with indirect prompt injection |
| https://prompting.ai.immersivelabs.com/ → https://immersivelabs.online/magic-link/WEl4SXijyy6eVfuUO27Pf15xtROvwinn/ | Immersive |
| https://reference.garak.ai/ → https://reference.garak.ai/en/latest/ | Garak Reference Documentation — garak documentation |
| https://research.checkpoint.com/2025/cursor-vulnerability-mcpoison/ | Cursor IDE's MCP Vulnerability - Check Point Research |
| https://robustbench.github.io/ | RobustBench: Adversarial robustness benchmark |
| https://saif.google/ | SAIF: Google's Guide to Secure AI |
| https://sbert.net/ | SentenceTransformers Documentation — Sentence Transformers documentation |
| https://scikit-learn.org/stable/auto_examples/model_selection/plot_underfitting_overfitting.html | Underfitting vs. Overfitting — scikit-learn 1.10.0 documentation |
| https://scikit-learn.org/stable/modules/clustering.html | 2.3. Clustering — scikit-learn 1.10.0 documentation |
| https://scikit-learn.org/stable/modules/cross_validation.html | 3.1. Cross-validation: evaluating estimator performance — scikit-learn 1.10.0 documentation |
| https://scikit-learn.org/stable/modules/model_evaluation.html | 3.4. Metrics and scoring: quantifying the quality of predictions — scikit-learn 1.10.0 documentation |
| https://scikit-learn.org/stable/modules/tree.html | 1.10. Decision Trees — scikit-learn 1.10.0 documentation |
| https://scikit-learn.org/stable/user_guide.html | User Guide — scikit-learn 1.10.0 documentation |
| https://seeing-theory.brown.edu/ | Seeing Theory |
| https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/ | The lethal trifecta for AI agents: private data, untrusted content, and external communication |
| https://simonwillison.net/series/prompt-injection/ | Simon Willison: Prompt injection |
| https://sites.google.com/view/compromptmized | Here Comes the AI Worm |
| https://stanford-cs336.github.io/spring2025/ → http://cs336.stanford.edu/spring2025/ | Stanford CS336 / Language Modeling from Scratch (2025) |
| https://tryhackme.com/resources/blog/introducing-the-ai-security-learning-path | TryHackMe / Introducing the AI Security Learning Path |
| https://web.stanford.edu/class/cs224n/ | Stanford CS 224N / Natural Language Processing with Deep Learning |
| https://www.anthropic.com/engineering/building-effective-agents → https://www.anthropic.com/research/building-effective-agents | Building effective AI agents \ Anthropic |
| https://www.anthropic.com/news/contextual-retrieval → https://www.anthropic.com/research/contextual-retrieval | Contextual retrieval in AI systems \ Anthropic |
| https://www.anthropic.com/news/disrupting-AI-espionage | Disrupting an AI-orchestrated cyber espionage campaign \ Anthropic |
| https://www.anthropic.com/news/model-safety-bug-bounty | Expanding our model safety bug bounty program \ Anthropic |
| https://www.anthropic.com/research/constitutional-classifiers | Constitutional Classifiers \ Anthropic |
| https://www.anthropic.com/research/many-shot-jailbreaking | Many-shot jailbreaking \ Anthropic |
| https://www.anthropic.com/research/prompt-injection-defenses | Mitigating prompt injections in browser use \ Anthropic |
| https://www.anthropic.com/research/small-samples-poison | A small number of samples can poison LLMs \ Anthropic |
| https://www.coursera.org/specializations/machine-learning-introduction | Machine Learning / Coursera |
| https://www.cs.cmu.edu/~mgormley/courses/10601/ | Introduction to Machine Learning / 10-301 + 10-601 / Spring 2026 |
| https://www.deeplearning.ai/short-courses/red-teaming-llm-applications/ → https://www.deeplearning.ai/courses/red-teaming-llm-applications | Red Teaming LLM Applications - DeepLearning.AI |
| https://www.deeplearningbook.org/ | Deep Learning |
| https://www.first.org/cvss/v4-0/ → https://www.first.org/cvss/v4.0/ | Common Vulnerability Scoring System |
| https://www.first.org/cvss/v4.0/specification-document | CVSS v4.0 Specification Document |
| https://www.hackaprompt.com/ | HackAPrompt 2.0 |
| https://www.microsoft.com/en-us/msrc/bounty-ai | Microsoft Copilot Bounty / MSRC |
| https://www.microsoft.com/en-us/security/blog/2023/08/07/microsoft-ai-red-team-building-future-of-safer-ai/ | Microsoft AI Red Team building future of safer AI / Microsoft Security Blog |
| https://www.ncsc.gov.uk/blog-post/thinking-about-security-ai-systems | Thinking about the security of AI systems / National Cyber Security Centre |
| https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development | Guidelines for secure AI system development / National Cyber Security Centre |
| https://www.nist.gov/itl/ai-risk-management-framework | SI Risk Management Framework / NIST |
| https://www.oligo.security/blog/critical-rce-vulnerability-in-anthropic-mcp-inspector-cve-2025-49596 | Critical RCE in Anthropic MCP Inspector (CVE-2025-49596) Enables Browser-Based Exploits |
| https://www.oligo.security/blog/shadowray-attack-ai-workloads-actively-exploited-in-the-wild | ShadowRay: First Known Attack Campaign Targeting AI Workloads Exploited In The Wild |
| https://www.promptfoo.dev/docs/red-team/ | LLM red teaming guide (open source) / Promptfoo |
| https://www.reversinglabs.com/blog/rl-identifies-malware-ml-model-hosted-on-hugging-face | Malicious ML models discovered on Hugging Face platform / RL Blog |
| https://www.statlearning.com/ | An Introduction to Statistical Learning |
| https://www.tenable.com/blog/how-tenable-research-discovered-a-critical-remote-code-execution-vulnerability-on-anthropic | How Tenable Research Discovered a Critical Remote Code Execution Vulnerability on Anthropic MCP Inspector - Blog / Tenable® |
| https://www.tenable.com/blog/the-trifecta-how-three-new-gemini-vulnerabilities-in-cloud-assist-search-model-and-browsing | Tenable discovers 3 vulnerabilities in Google Gemini / Tenable® |
| https://www.wiz.io/blog/38-terabytes-of-private-data-accidentally-exposed-by-microsoft-ai-researchers | 38TB of data accidentally exposed by Microsoft AI researchers / Wiz Blog |
| https://www.wiz.io/blog/probllama-ollama-vulnerability-cve-2024-37032 | Probllama: Ollama Remote Code Execution Vulnerability (CVE-2024-37032) – Overview and Mitigations / Wiz Blog |
| https://www.wiz.io/blog/tag/research | Posts tagged #Research / Wiz Blog |
| https://www.wiz.io/blog/wiz-and-hugging-face-address-risks-to-ai-infrastructure | Hugging Face works with Wiz to strengthen AI cloud security / Wiz Blog |
| https://www.wiz.io/blog/wiz-research-uncovers-exposed-deepseek-database-leak | Wiz Research Uncovers Exposed DeepSeek Database Leaking Sensitive Information, Including Chat History / Wiz Blog |
| https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ | Neural Networks: Zero to Hero — Andrej Karpathy |
| https://www.youtube.com/playlist?list=PLKnIA16_RmvYuZauWaPlRTC54KxSNLtNn | 100 Days of Deep Learning — CampusX |
| https://www.youtube.com/playlist?list=PLKnIA16_Rmvbr7zKYQuBfsVkjoLcJgxHH | 100 Days of Machine Learning / CampusX — CampusX |
| https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr | Essence of calculus — 3Blue1Brown |
| https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi | Neural networks — 3Blue1Brown |
| https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab | Essence of linear algebra — 3Blue1Brown |
| https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF | Machine Learning — StatQuest with Josh Starmer |
| https://www.youtube.com/playlist?list=PLblh5JKOoLUK0FLuzwntyYI10UQFUhsY9 | Statistics Fundamentals — StatQuest with Josh Starmer |
| https://www.youtube.com/playlist?list=PLoROMvodv4rNiJRchCzutFw5ItR_Z27CM | Stanford CS25 - Transformers United — Stanford Online |
| https://www.youtube.com/playlist?list=PLqYmG7hTraZCDxZ44o4p3N5Anz3lLRVZF | DeepMind x UCL / Deep Learning Lecture Series 2020 — Google DeepMind |
| https://www.youtube.com/watch?v=4b5d3muPQmA | StatQuest: K-means clustering — StatQuest with Josh Starmer |
| https://www.youtube.com/watch?v=4jRBRDbJemM | ROC and AUC, Clearly Explained! — StatQuest with Josh Starmer |
| https://www.youtube.com/watch?v=7ArmBVF2dCs | Linear Regression, Clearly Explained!!! — StatQuest with Josh Starmer |
| https://www.youtube.com/watch?v=7xTGNNLPyMI | Deep Dive into LLMs like ChatGPT — Andrej Karpathy |
| https://www.youtube.com/watch?v=9-Jl0dxWQs8 | How might LLMs store facts / Deep Learning Chapter 7 — 3Blue1Brown |
| https://www.youtube.com/watch?v=CqOfi41LfDw | The Essential Main Ideas of Neural Networks — StatQuest with Josh Starmer |
| https://www.youtube.com/watch?v=EuBBz3bI-aA | Machine Learning Fundamentals: Bias and Variance — StatQuest with Josh Starmer |
| https://www.youtube.com/watch?v=HZGCoVF3YvM | Bayes theorem, the geometry of changing beliefs — 3Blue1Brown |
| https://www.youtube.com/watch?v=IHZwWFHWa-w | Gradient descent, how neural networks learn / Deep Learning Chapter 2 — 3Blue1Brown |
| https://www.youtube.com/watch?v=IN2XmBhILt4 | Neural Networks Pt. 2: Backpropagation Main Ideas — StatQuest with Josh Starmer |
| https://www.youtube.com/watch?v=Ilg3gGewQ5U | Backpropagation, intuitively / Deep Learning Chapter 3 — 3Blue1Brown |
| https://www.youtube.com/watch?v=Kdsp6soqA7o | Machine Learning Fundamentals: The Confusion Matrix — StatQuest with Josh Starmer |
| https://www.youtube.com/watch?v=LPZh9BOjkQs | Large Language Models explained briefly — 3Blue1Brown |
| https://www.youtube.com/watch?v=LyGKycYT2v0 | Dot products and duality / Chapter 9, Essence of linear algebra — 3Blue1Brown |
| https://www.youtube.com/watch?v=Q81RR3yKn30 | Regularization Part 1: Ridge (L2) Regression — StatQuest with Josh Starmer |
| https://www.youtube.com/watch?v=VMj-3S1tku0 | The spelled-out intro to neural networks and backpropagation: building micrograd — Andrej Karpathy |
| https://www.youtube.com/watch?v=WUvTyaaNkzM | The essence of calculus — 3Blue1Brown |
| https://www.youtube.com/watch?v=XkY2DOUCWMU | Matrix multiplication as composition / Chapter 4, Essence of linear algebra — 3Blue1Brown |
| https://www.youtube.com/watch?v=YG15m2VwSjA | Visualizing the chain rule and product rule / Chapter 4, Essence of calculus — 3Blue1Brown |
| https://www.youtube.com/watch?v=ZXiruGOCn9s | What are Transformers (Machine Learning Model)? — IBM Technology |
| https://www.youtube.com/watch?v=_L39rN6gz7Y | Decision and Classification Trees, Clearly Explained!!! — StatQuest with Josh Starmer |
| https://www.youtube.com/watch?v=aircAruvnKk | But what is a neural network? / Deep learning chapter 1 — 3Blue1Brown |
| https://www.youtube.com/watch?v=eMlx5fFNoYc | Attention in transformers, step-by-step / Deep Learning Chapter 6 — 3Blue1Brown |
| https://www.youtube.com/watch?v=fNk_zzaMoSs | Vectors / Chapter 1, Essence of linear algebra — 3Blue1Brown |
| https://www.youtube.com/watch?v=fSytzGwwBVw | Machine Learning Fundamentals: Cross Validation — StatQuest with Josh Starmer |
| https://www.youtube.com/watch?v=kCc8FmEb1nY | Let's build GPT: from scratch, in code, spelled out. — Andrej Karpathy |
| https://www.youtube.com/watch?v=kYB8IZa5AuE | Linear transformations and matrices / Chapter 3, Essence of linear algebra — 3Blue1Brown |
| https://www.youtube.com/watch?v=pYxNSUDSFH4 | In Statistics, Probability is not Likelihood. — StatQuest with Josh Starmer |
| https://www.youtube.com/watch?v=rzFX5NWojp0 | The Normal Distribution, Clearly Explained!!! — StatQuest with Josh Starmer |
| https://www.youtube.com/watch?v=sDv4f4s2SB8 | Gradient Descent, Step-by-Step — StatQuest with Josh Starmer |
| https://www.youtube.com/watch?v=tIeHLnjs5U8 | Backpropagation calculus / Deep Learning Chapter 4 — 3Blue1Brown |
| https://www.youtube.com/watch?v=vP06aMoz4v8 | Machine Learning Fundamentals: Sensitivity and Specificity — StatQuest with Josh Starmer |
| https://www.youtube.com/watch?v=wjZofJX0v4M | Transformers, the tech behind LLMs / Deep Learning Chapter 5 — 3Blue1Brown |
| https://www.youtube.com/watch?v=yIYKR4sgzI8 | StatQuest: Logistic Regression — StatQuest with Josh Starmer |
| https://www.youtube.com/watch?v=zduSFxRajkE | Let's build the GPT Tokenizer — Andrej Karpathy |
| https://www.youtube.com/watch?v=zeJD6dqJ5lo | But what is the Central Limit Theorem? — 3Blue1Brown |
| https://www.youtube.com/watch?v=zjkBMFhNj_g | [1hr Talk] Intro to Large Language Models — Andrej Karpathy |
