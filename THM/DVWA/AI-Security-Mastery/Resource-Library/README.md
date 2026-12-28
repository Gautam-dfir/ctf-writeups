# Resource Library

Every resource below was checked on **2026-12-17**: HTTP status plus page title, YouTube oEmbed for videos, and the arXiv API for papers. Results, failures and exclusions are in [Link-Verification-Report.md](Link-Verification-Report.md). Re-run the checks any time with `python Resource-Library/_verification/verify_links.py`.

**Legend:** ⭐ core (used in a lesson) · 📘 optional depth · 🟢 Beginner · 🟡 Intermediate · 🔴 Advanced · 💲 paid · ⚠️ blocks automated checks (verified by search or manually; open in a browser) · 🇮🇳 Hindi.

**Selection rules:** free before paid; official docs and original research before summaries; one best resource per concept, not five equivalent ones; CPU-friendly first.

---

## 1. Mathematics & ML foundations (Month 1)

| | Resource | Org / author | Use this part | Level | Time | Why | Cost |
|---|---|---|---|---|---|---|---|
| ⭐ | [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) | Google | Linear & logistic regression, classification, overfitting, neural networks, embeddings, LLMs | 🟢 | ~15 h total | Short, interactive, practical | Free |
| ⭐ | [Intro to ML: What is ML?](https://developers.google.com/machine-learning/intro-to-ml/what-is-ml) / [Problem framing](https://developers.google.com/machine-learning/problem-framing) | Google | Full | 🟢 | 1 h | Vocabulary + framing | Free |
| ⭐ | [Essence of linear algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab) | 3Blue1Brown | Ch. 1–4, 9 | 🟢 | 2 h | Geometric intuition for vectors and matrices | Free |
| ⭐ | [Essence of calculus](https://www.youtube.com/playlist?list=PLZHQObOWTQDMsr9K-rj53DwVRMYO3t5Yr) | 3Blue1Brown | Ch. 1–4 | 🟢 | 1.5 h | Derivatives, chain rule | Free |
| ⭐ | [StatQuest: Machine Learning](https://www.youtube.com/playlist?list=PLblh5JKOoLUICTaGLRoHQDuF_7q2GfuJF) / [Statistics Fundamentals](https://www.youtube.com/playlist?list=PLblh5JKOoLUK0FLuzwntyYI10UQFUhsY9) | Josh Starmer | Videos linked from each lesson | 🟢 | 10–20 min each | Clearest beginner explanations | Free |
| ⭐🇮🇳 | [100 Days of Machine Learning](https://www.youtube.com/playlist?list=PLKnIA16_Rmvbr7zKYQuBfsVkjoLcJgxHH) | CampusX (Nitish Singh) | Matching topic videos (Hindi) | 🟢 | as needed | Hindi alternative for every Month 1 topic | Free |
| ⭐ | [Mathematics for Machine Learning](https://mml-book.github.io/) | Deisenroth, Faisal, Ong | Ch. 2–3 (linear algebra, geometry), 5 (vector calculus), 6 (probability) | 🟡 | reference | Rigorous, free PDF | Free |
| 📘 | [MIT 18.06 Linear Algebra](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/) | MIT OCW (Gilbert Strang) | Lectures 1–6, 14–16 | 🟡 | 10 h | Deep linear algebra if you enjoy it | Free |
| 📘 | [CS229: Machine Learning](https://cs229.stanford.edu/) / [main notes PDF](https://cs229.stanford.edu/main_notes.pdf) | Stanford (Andrew Ng, Tengyu Ma) | Notes Part I (linear/logistic regression, GLMs), Part VI (learning theory) | 🔴 | reference | Mathematical depth | Free |
| 📘 | [An Introduction to Statistical Learning](https://www.statlearning.com/) | James, Witten, Hastie, Tibshirani | Ch. 2, 4, 5, 8 | 🟡 | reference | Best book on classic ML + evaluation | Free PDF |
| 📘 | [Seeing Theory](https://seeing-theory.brown.edu/) | Brown University | Basic probability, Bayesian inference | 🟢 | 1 h | Interactive probability | Free |
| 📘 | [The Matrix Calculus You Need for Deep Learning](https://explained.ai/matrix-calculus/) | Terence Parr, Jeremy Howard | Full | 🟡 | 2 h | Bridges scalar calculus → backprop | Free |
| 📘 | [CS50's Introduction to AI with Python](https://cs50.harvard.edu/ai/) | Harvard | Lectures 4–5 (learning, neural networks) | 🟢 | 4 h | Alternative broad intro | Free |
| ⭐ | [NumPy: absolute basics](https://numpy.org/doc/stable/user/absolute_beginners.html) · [Broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html) | NumPy | Full | 🟢 | 1.5 h | Official docs | Free |
| ⭐ | [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html) | pandas | Full | 🟢 | 45 min | Official | Free |
| ⭐ | [Matplotlib quick start](https://matplotlib.org/stable/users/explain/quick_start.html) | Matplotlib | Full | 🟢 | 30 min | Official | Free |
| ⭐ | [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html) | scikit-learn | §1.10 trees, §2.3 clustering, §3.1 cross-validation, §3.4 metrics | 🟢–🟡 | reference | API + theory | Free |
| ⭐ | [A Neural Network Playground](https://playground.tensorflow.org/) | TensorFlow / Google | XOR, spiral datasets | 🟢 | 30 min | Build intuition by clicking | Free |
| 📘 ⚠️ | [Kaggle Learn: Python](https://www.kaggle.com/learn/python), [Pandas](https://www.kaggle.com/learn/pandas), [Intro to ML](https://www.kaggle.com/learn/intro-to-machine-learning) | Kaggle | Full | 🟢 | 3–4 h each | Browser notebooks, no setup | Free (account) |
| 📘💲 | [Machine Learning Specialization](https://www.coursera.org/specializations/machine-learning-introduction) | DeepLearning.AI / Stanford (Andrew Ng) | Course 1–2 | 🟢 | 2–3 months | Only if you want a certificate; MLCC + StatQuest cover the same ground free | Paid certificate (free audit may be available) |
| 📘 | [UCI Phishing Websites](https://archive.ics.uci.edu/dataset/327/phishing+websites) · [SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection) | UCI ML Repository | Datasets | 🟢 | — | Real security-flavoured datasets | Free |

## 2. Deep learning & PyTorch (Month 2)

| | Resource | Org / author | Use this part | Level | Time | Why | Cost |
|---|---|---|---|---|---|---|---|
| ⭐ | [Neural networks playlist](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi) | 3Blue1Brown | Ch. 1–7 | 🟢 | 3 h | Intuition from neurons to transformers | Free |
| ⭐ | [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html) ([playlist](https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ)) | Andrej Karpathy | micrograd, makemore 1, GPT, tokenizer | 🟡 | ~15 h | Build everything from scratch | Free |
| ⭐ | [micrograd](https://github.com/karpathy/micrograd) · [nanoGPT](https://github.com/karpathy/nanoGPT) · [minbpe](https://github.com/karpathy/minbpe) | Andrej Karpathy | Code | 🟡 | — | Readable reference implementations | Free |
| ⭐ | [PyTorch: Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) · [Autograd](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html) | PyTorch | All "basics" pages | 🟢 | 3 h | Official | Free |
| ⭐ | [MIT 6.S191 Introduction to Deep Learning](https://introtodeeplearning.com/) | MIT (Amini) | Lectures 1–3 + labs | 🟢 | 6 h | Concise modern overview | Free |
| ⭐ | [CS231n course notes](https://cs231n.github.io/) | Stanford | Optimization 1–2, Neural Networks 1–3, CNNs | 🟡 | 6 h | Best written DL notes | Free |
| ⭐🇮🇳 | [100 Days of Deep Learning](https://www.youtube.com/playlist?list=PLKnIA16_RmvYuZauWaPlRTC54KxSNLtNn) | CampusX | Matching topic videos (Hindi) | 🟢 | as needed | Hindi DL coverage | Free |
| 📘 | [Dive into Deep Learning](https://d2l.ai/) | Zhang, Lipton, Li, Smola | Ch. 3–7, 9–11 | 🟡 | reference | Executable textbook (PyTorch) | Free |
| 📘 | [Deep Learning (book)](https://www.deeplearningbook.org/) | Goodfellow, Bengio, Courville | Ch. 6–8; Ch. 7.13 adversarial training | 🔴 | reference | Theory reference | Free online |
| 📘 | [CMU 11-785 Intro to Deep Learning](https://deeplearning.cs.cmu.edu/) | CMU (Bhiksha Raj) | Lectures on MLPs, CNNs, RNNs | 🟡 | reference | Thorough lectures + homeworks | Free |
| 📘 | [DeepMind x UCL Deep Learning Lecture Series 2020](https://www.youtube.com/playlist?list=PLqYmG7hTraZCDxZ44o4p3N5Anz3lLRVZF) | Google DeepMind / UCL | Lectures 1–3, 7–8 | 🟡 | 8 h | Research-grade lectures | Free |
| 📘 | [Deep Learning Systems](https://dlsyscourse.org/) | CMU (Chen, Kolter) | Automatic differentiation lectures | 🔴 | reference | How frameworks work inside | Free |
| 📘 | [CMU 10-601 Introduction to ML](https://www.cs.cmu.edu/~mgormley/courses/10601/) | CMU (Matt Gormley) | Lecture slides on backprop, learning theory | 🟡 | reference | Rigorous course | Free |

## 3. NLP, transformers & LLM internals (Month 2)

| | Resource | Org / author | Use this part | Level | Time | Why | Cost |
|---|---|---|---|---|---|---|---|
| ⭐ | [Transformers, the tech behind LLMs (DL Ch. 5)](https://www.youtube.com/watch?v=wjZofJX0v4M) · [Attention in transformers (Ch. 6)](https://www.youtube.com/watch?v=eMlx5fFNoYc) · [How might LLMs store facts (Ch. 7)](https://www.youtube.com/watch?v=9-Jl0dxWQs8) | 3Blue1Brown | Full | 🟢 | 1.2 h | Best visual explanation | Free |
| ⭐ | [Let's build GPT: from scratch, in code, spelled out.](https://www.youtube.com/watch?v=kCc8FmEb1nY) | Andrej Karpathy | Full | 🟡 | 2 h | Implement attention yourself | Free |
| ⭐ | [Let's build the GPT Tokenizer](https://www.youtube.com/watch?v=zduSFxRajkE) | Andrej Karpathy | Full | 🟡 | 2.2 h | Tokenizer quirks = attack surface | Free |
| ⭐ | [[1hr Talk] Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) | Andrej Karpathy | Full (incl. LLM security section at the end) | 🟢 | 1 h | Big picture + jailbreaks/injection overview | Free |
| ⭐ | [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI) | Andrej Karpathy | Pretraining, SFT, RL sections | 🟢 | 3.5 h | Full LLM training lifecycle | Free |
| ⭐ | [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) | Jay Alammar | Full | 🟢 | 1 h | Diagrams | Free |
| ⭐ | [The Annotated Transformer](https://nlp.seas.harvard.edu/annotated-transformer/) | Harvard NLP | Full | 🟡 | 3 h | Line-by-line implementation | Free |
| ⭐ | [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1) | Hugging Face | Ch. 1–2, 6 (tokenizers) | 🟢 | 6 h | Practical transformers library usage | Free |
| ⭐ | [How to generate text](https://huggingface.co/blog/how-to-generate) | Hugging Face | Full | 🟢 | 30 min | Decoding: greedy, beam, top-k/p, temperature | Free |
| ⭐ | [Illustrating RLHF](https://huggingface.co/blog/rlhf) | Hugging Face | Full | 🟢 | 30 min | Alignment training pipeline | Free |
| ⭐ | [CS224N: NLP with Deep Learning](https://web.stanford.edu/class/cs224n/) | Stanford | Word vectors, attention, transformers, pretraining lectures | 🟡 | 10 h | Canonical NLP course | Free |
| 📘 | [CS336: Language Modeling from Scratch](https://stanford-cs336.github.io/spring2025/) | Stanford | Tokenization, architecture, alignment lectures | 🔴 | reference | Build an LLM end to end | Free |
| 📘 | [Stanford CS25 – Transformers United](https://www.youtube.com/playlist?list=PLoROMvodv4rNiJRchCzutFw5ItR_Z27CM) | Stanford Online | Guest lectures as interest dictates | 🟡 | 1 h each | Research talks | Free |
| 📘 | [CMU Advanced NLP (Fall 2024)](https://phontron.com/class/anlp2024/) | CMU (Graham Neubig) | Prompting, RAG, agents lectures | 🟡 | reference | Modern LLM topics | Free |
| 📘 | [Attention? Attention!](https://lilianweng.github.io/posts/2018-06-24-attention/) | Lilian Weng | Full | 🟡 | 1 h | Attention variants survey | Free |
| 📘 | [What are Transformers (Machine Learning Model)?](https://www.youtube.com/watch?v=ZXiruGOCn9s) | IBM Technology | Full | 🟢 | 6 min | Very short orientation | Free |
| 📘 | [Large Language Models explained briefly](https://www.youtube.com/watch?v=LPZh9BOjkQs) | 3Blue1Brown | Full | 🟢 | 8 min | Orientation | Free |
| 📘 | [Quantization overview](https://huggingface.co/docs/transformers/main/en/quantization/overview) | Hugging Face | Full | 🟡 | 30 min | Run models on CPU | Free |

## 4. Local LLMs, RAG & agents tooling (Months 2, 5)

| | Resource | Org / author | Use this part | Level | Why | Cost |
|---|---|---|---|---|---|---|
| ⭐ | [Ollama](https://ollama.com/) · models [qwen2.5](https://ollama.com/library/qwen2.5), [llama3.2](https://ollama.com/library/llama3.2), [nomic-embed-text](https://ollama.com/library/nomic-embed-text) | Ollama | Install, API | 🟢 | Run LLMs locally on CPU | Free |
| ⭐ | [llama.cpp](https://github.com/ggml-org/llama.cpp) | ggml-org | README, quantization | 🟡 | CPU inference engine under many tools | Free |
| ⭐ | [Chroma docs](https://docs.trychroma.com/) ([GitHub](https://github.com/chroma-core/chroma)) | Chroma | Getting started | 🟢 | Simple local vector DB | Free |
| ⭐ | [Sentence Transformers](https://sbert.net/) | UKP / Hugging Face | Quickstart, semantic search | 🟢 | Embedding models | Free |
| 📘 | [FAISS](https://github.com/facebookresearch/faiss) | Meta | README | 🟡 | Vector search internals | Free |
| ⭐ | [Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) | Anthropic | Full | 🟡 | Practical RAG engineering | Free |
| ⭐ | [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) | Anthropic | Full | 🟡 | Agent patterns you'll attack and harden | Free |
| ⭐ | [Hugging Face AI Agents Course](https://huggingface.co/learn/agents-course/unit0/introduction) | Hugging Face | Units 1–2 | 🟢 | Tool calling, agent loops | Free |
| ⭐ | [Model Context Protocol](https://modelcontextprotocol.io/) | MCP project (Anthropic-initiated) | Concepts, architecture, spec | 🟡 | The protocol you'll attack in Month 5 | Free |
| 📘 | [LLM Agents MOOC (Fall 2024)](https://llmagents-learning.org/f24) | UC Berkeley | Lectures on agents, safety | 🟡 | Research overview of agents | Free |
| 📘 | [LangChain](https://github.com/langchain-ai/langchain) · [LlamaIndex docs](https://docs.llamaindex.ai/) | LangChain / LlamaIndex | Quickstarts | 🟡 | Frameworks commonly found in targets | Free |
| 📘 | [Gemma docs](https://ai.google.dev/gemma/docs) · [SmolLM2-135M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct) | Google / Hugging Face | — | 🟢 | Tiny open models for CPU white-box experiments | Free |

## 5. Adversarial machine learning (Month 3)

| | Resource | Org / author | Use this part | Level | Time | Why | Cost |
|---|---|---|---|---|---|---|---|
| ⭐ | [Adversarial Robustness – Theory and Practice](https://adversarial-ml-tutorial.org/) | Zico Kolter, Aleksander Madry | Ch. 1–4 | 🟡 | 6 h | The best hands-on tutorial; PyTorch code | Free |
| ⭐ | [PyTorch: Adversarial Example Generation](https://docs.pytorch.org/tutorials/beginner/fgsm_tutorial.html) | PyTorch | Full | 🟢 | 1 h | FGSM in PyTorch | Free |
| ⭐ | [Adversarial Robustness Toolbox (ART)](https://github.com/Trusted-AI/adversarial-robustness-toolbox) · [docs](https://adversarial-robustness-toolbox.readthedocs.io/) | Trusted-AI / LF AI | Evasion, poisoning, extraction, inference modules + notebooks | 🟡 | — | Most complete attack/defense library | Free |
| ⭐ | [Foolbox](https://github.com/bethgelab/foolbox) · [docs](https://foolbox.readthedocs.io/) | Bethge Lab | Getting started | 🟡 | — | Clean attack API | Free |
| ⭐ | [torchattacks](https://github.com/Harry24k/adversarial-attacks-pytorch) | Hoki Kim | README | 🟢 | — | Simplest PyTorch attacks | Free |
| ⭐ | [RobustBench](https://robustbench.github.io/) | Croce, Andriushchenko, et al. | Leaderboards, model zoo | 🟡 | — | Standardized robustness evaluation | Free |
| 📘 | [CleverHans](https://github.com/cleverhans-lab/cleverhans) | CleverHans Lab | Tutorials | 🟡 | — | Historic reference implementations | Free |
| 📘 | [TextAttack](https://github.com/QData/TextAttack) | UVA QData | Recipes | 🟡 | — | NLP adversarial attacks | Free |
| ⭐ | [ML Privacy Meter](https://github.com/privacytrustlab/ml_privacy_meter) | NUS Privacy & Trust Lab | Tutorials | 🟡 | — | Membership-inference auditing | Free |
| ⭐ | [gradient science](https://gradientscience.org/) | MadryLab (MIT) | Posts on robustness, "features not bugs" | 🟡 | — | Research explained by the authors | Free |
| 📘 | [Nicholas Carlini's site](https://nicholas.carlini.com/) | Nicholas Carlini | Papers, blog, talks | 🔴 | — | Adversarial ML, privacy, LLM attacks | Free |
| 📘 | [Adversarial Attacks on LLMs](https://lilianweng.github.io/posts/2023-10-25-adv-attack-llm/) | Lilian Weng | Full | 🟡 | 1.5 h | Survey bridging Month 3 → Month 4 | Free |
| 📘 | [MIT 6.5940 TinyML and Efficient Deep Learning](https://hanlab.mit.edu/courses/2024-fall-65940) | MIT HAN Lab | Quantization, pruning lectures | 🔴 | reference | Efficiency techniques (quantization effects on robustness) | Free |
| 📘 | [Counterfit](https://github.com/Azure/counterfit) | Microsoft (Azure) | README | 🟡 | — | Historic automation layer for ML attacks (wraps ART/TextAttack) | Free |

## 6. AI security guidance, taxonomies & frameworks (Months 3–6)

| | Resource | Org | Use this part | Level | Why | Cost |
|---|---|---|---|---|---|---|
| ⭐ ⚠️ | [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/) ([archive](https://genai.owasp.org/llm-top-10/)) | OWASP GenAI Security Project | All 10 entries | 🟢 | Industry-standard LLM risk taxonomy | Free |
| ⭐ ⚠️ | [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | OWASP GenAI Security Project | All entries | 🟡 | Agent-specific risks (released 2025-12-09) | Free |
| ⭐ ⚠️ | [Agentic AI – Threats and Mitigations](https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/) | OWASP GenAI Security Project | Threat model + taxonomy | 🟡 | Agent threat modeling | Free |
| ⭐ | [LLM Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) | OWASP | Full | 🟡 | Defender's checklist | Free |
| ⭐ | [OWASP AI Exchange](https://owaspai.org/) | OWASP | Threats overview, controls | 🟡 | Broad AI security body of knowledge | Free |
| 📘 | [OWASP ML Security Top 10](https://owasp.org/www-project-machine-learning-security-top-10/) | OWASP | Entries | 🟢 | Classic-ML risks | Free |
| ⭐ | [OWASP AIVSS](https://aivss.owasp.org/) | OWASP | Scoring method | 🟡 | AI-specific vulnerability severity scoring | Free |
| ⭐ | [MITRE ATLAS](https://atlas.mitre.org/) | MITRE | Matrix, techniques, case studies (navigate from the home page; deep links are client-side) | 🟡 | ATT&CK-style taxonomy for AI attacks | Free |
| ⭐ | [NIST AI 100-2 E2025: Adversarial Machine Learning – Taxonomy and Terminology](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf) | NIST | §2 PredAI, §3 GenAI attacks | 🟡 | Authoritative taxonomy | Free |
| ⭐ | [AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) · [AI RMF 1.0 (AI 100-1)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) · [GenAI Profile (AI 600-1)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) | NIST | Core functions (Govern/Map/Measure/Manage); GenAI risk list | 🟡 | Governance language used by employers | Free |
| ⭐ | [Secure AI Framework (SAIF)](https://saif.google/) | Google | Risk map, controls | 🟡 | Practitioner framework | Free |
| ⭐ | [Failure Modes in Machine Learning](https://learn.microsoft.com/en-us/security/engineering/failure-modes-in-machine-learning) · [Threat Modeling AI/ML Systems](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) | Microsoft | Full | 🟢 | Threat-model questions for ML systems | Free |
| ⭐ | [Microsoft AI Red Team](https://learn.microsoft.com/en-us/security/ai-red-team/) · [Planning red teaming for LLMs](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/red-teaming) | Microsoft | Full | 🟡 | How a large AI red team works | Free |
| 📘 | [Microsoft AI Red Team building future of safer AI](https://www.microsoft.com/en-us/security/blog/2023/08/07/microsoft-ai-red-team-building-future-of-safer-ai/) | Microsoft Security blog | Full | 🟢 | History & lessons | Free |
| ⭐ | [NVIDIA AI Red Team: An Introduction](https://developer.nvidia.com/blog/nvidia-ai-red-team-an-introduction/) · [Practical LLM Security Advice](https://developer.nvidia.com/blog/practical-llm-security-advice-from-the-nvidia-ai-red-team/) | NVIDIA | Full | 🟡 | Methodology + common real findings | Free |
| ⭐ | [Guidelines for secure AI system development](https://www.ncsc.gov.uk/collection/guidelines-secure-ai-system-development) · [Thinking about the security of AI systems](https://www.ncsc.gov.uk/blog-post/thinking-about-security-ai-systems) | UK NCSC (+ CISA & partners) | Full | 🟢 | Government secure-by-design guidance | Free |
| ⭐ | [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices) | MCP specification | Full | 🟡 | Confused deputy, token passthrough, session hijacking | Free |
| ⭐ | [Understanding prompt injections](https://openai.com/index/prompt-injections/) · [Safety best practices](https://platform.openai.com/docs/guides/safety-best-practices) | OpenAI | Full | 🟢 | Vendor view on injection | Free |
| ⭐ | [Mitigating the risk of prompt injections in browser use](https://www.anthropic.com/research/prompt-injection-defenses) · [Many-shot jailbreaking](https://www.anthropic.com/research/many-shot-jailbreaking) · [Constitutional Classifiers](https://www.anthropic.com/research/constitutional-classifiers) · [A small number of samples can poison LLMs](https://www.anthropic.com/research/small-samples-poison) | Anthropic | Full | 🟡 | Vendor research on attacks and defenses | Free |
| 📘 | [Mitigate jailbreaks and prompt injections](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks) | Anthropic docs | Full | 🟢 | Developer-side mitigations | Free |
| 📘 | [Prompt Hacking](https://learnprompting.org/docs/prompt_hacking/introduction) | Learn Prompting | Injection, leaking, jailbreaking pages | 🟢 | Beginner taxonomy | Free |
| ⭐ | [Simon Willison: prompt injection series](https://simonwillison.net/series/prompt-injection/) · [The lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) | Simon Willison | Read chronologically | 🟢 | Clearest thinking on why injection is unsolved | Free |

## 7. Hands-on platforms & intentionally vulnerable targets (Months 4–6)

All are authorized practice targets **within their own terms**. Read each platform's rules.

| | Platform | Org | What to do | Level | Time | Cost |
|---|---|---|---|---|---|---|
| ⭐ | [Web LLM attacks](https://portswigger.net/web-security/llm-attacks) + labs: [excessive agency](https://portswigger.net/web-security/llm-attacks/lab-exploiting-llm-apis-with-excessive-agency), [vulnerabilities in LLM APIs](https://portswigger.net/web-security/llm-attacks/lab-exploiting-vulnerabilities-in-llm-apis), [indirect prompt injection](https://portswigger.net/web-security/llm-attacks/lab-indirect-prompt-injection), [insecure output handling](https://portswigger.net/web-security/llm-attacks/lab-exploiting-insecure-output-handling-in-llms) | PortSwigger Web Security Academy | All 4 labs | 🟡 | 6 h | Free (account) |
| ⭐ | [Gandalf: Agent Breaker](https://play.lakera.ai/agent-breaker) | Lakera | Agentic-app scenarios (tool, RAG, memory attacks). **Note:** as of 2026-12-17 the classic password-level game at `gandalf.lakera.ai` (incl. `/baseline`) redirects here; for classic password-style levels use Immersive Labs / GPA / Prompt Airlines below | 🟡 | 3–6 h | Free |
| ⭐ | [AI Red Teaming Playground Labs](https://github.com/microsoft/AI-Red-Teaming-Playground-Labs) | Microsoft | Self-hosted challenges (needs an LLM endpoint; local Ollama via OpenAI-compatible API works for many) | 🟡 | 8 h | Free |
| ⭐ | [Damn Vulnerable MCP Server](https://github.com/harishsg993010/damn-vulnerable-MCP-server) | Harish SG (community) | 10 challenges, run locally | 🟡 | 6 h | Free |
| ⭐ | [Damn Vulnerable LLM Agent](https://github.com/WithSecureLabs/damn-vulnerable-llm-agent) (now ReversecLabs) | WithSecure / Reversec Labs | ReAct agent injection | 🟡 | 2 h | Free |
| 📘 | [AIGoat](https://github.com/orcasecurity-research/AIGoat) | Orca Security | Vulnerable AI infra (AWS; **costs money, deploy only in your own account and destroy after**) | 🔴 | 6 h | Free code, cloud cost |
| 📘 | [Crucible](https://crucible.dreadnode.io/) | Dreadnode | AI/ML CTF challenges | 🟡–🔴 | ongoing | Free tier |
| 📘 | [Prompt Airlines](https://promptairlines.com/) | Wiz | Prompt-injection CTF | 🟢 | 1 h | Free |
| 📘 | [Immersive Labs prompting](https://prompting.ai.immersivelabs.com/) | Immersive Labs | Levels | 🟢 | 1–2 h | Free |
| 📘 | [GPT Prompt Attack](https://gpa.43z.one/) | 43z.one | Prompt-leak golf | 🟢 | 1 h | Free |
| 📘 | [HackAPrompt](https://www.hackaprompt.com/) | Learn Prompting | Competitions/tracks | 🟡 | varies | Free |
| 📘 ⚠️ | [Gray Swan Arena](https://app.grayswan.ai/arena) | Gray Swan AI | Red-teaming competitions (check rules) | 🔴 | varies | Free; prizes |
| ⭐ ⚠️ | TryHackMe AI Security path ([announcement](https://tryhackme.com/resources/blog/introducing-the-ai-security-learning-path)), e.g. rooms [Prompt Injection](https://tryhackme.com/room/promptinjectionls), [LLM Security](https://tryhackme.com/room/llmsecurity), [AI Security Threats](https://tryhackme.com/room/aisecuritythreats) | TryHackMe | Path launched April 2026 (25 rooms / 5 modules per TryHackMe's blog) | 🟢–🟡 | 25+ h | Free rooms + 💲 premium |
| 📘💲 | [AI Red Teamer job-role path](https://academy.hackthebox.com/path/preview/ai-red-teamer) | Hack The Box Academy (with Google) | 12 modules: ML fundamentals → prompt injection → evasion, privacy, supply chain | 🟡–🔴 | 80+ h | Paid. The one paid resource worth it if you want a structured lab-heavy certification track (HTB "COAE" exam) |
| 📘 | [Red Teaming LLM Applications](https://www.deeplearning.ai/short-courses/red-teaming-llm-applications/) | DeepLearning.AI × Giskard | Full | 🟢 | 1 h | Free |

## 8. Offensive, evaluation & defensive tooling (Months 4–6)

| | Tool | Org | Purpose | Level | Cost |
|---|---|---|---|---|---|
| ⭐ | [garak](https://github.com/NVIDIA/garak) · [user docs](https://docs.garak.ai/) · [reference](https://reference.garak.ai/) | NVIDIA | LLM vulnerability scanner (probes/detectors) | 🟡 | Free |
| ⭐ | [PyRIT](https://github.com/Azure/PyRIT) ([docs](https://azure.github.io/PyRIT/)) | Microsoft | Multi-turn red-teaming orchestration, scorers, converters | 🟡 | Free |
| ⭐ | [promptfoo](https://github.com/promptfoo/promptfoo) · [red-team guide](https://www.promptfoo.dev/docs/red-team/) | Promptfoo | Eval + red-team configs, CI integration | 🟡 | Free (OSS) |
| ⭐ | [llm-attacks (GCG)](https://github.com/llm-attacks/llm-attacks) · [project page](https://llm-attacks.org/) | Zou et al. (CMU) | Reference code for GCG suffix attacks (GPU-heavy; study the code, run tiny models) | 🔴 | Free |
| ⭐ | [Inspect](https://inspect.aisi.org.uk/) | UK AI Security Institute | Evaluation framework | 🟡 | Free |
| 📘 | [PurpleLlama](https://github.com/meta-llama/PurpleLlama) | Meta | CyberSecEval, Llama Guard, Prompt Guard | 🟡 | Free |
| 📘 | [LLM Guard](https://github.com/protectai/llm-guard) · [Rebuff](https://github.com/protectai/rebuff) | Protect AI | Input/output scanners, injection detection (you'll test their limits) | 🟡 | Free |
| 📘 | [NeMo Guardrails](https://github.com/NVIDIA/NeMo-Guardrails) | NVIDIA | Programmable guardrails | 🟡 | Free |
| 📘 | [Giskard](https://github.com/Giskard-AI/giskard) | Giskard | LLM testing library | 🟡 | Free |
| 📘 | [PromptBench](https://github.com/microsoft/promptbench) (archived) | Microsoft | Robustness evaluation of prompts | 🟡 | Free |
| ⭐ | [mcp-scan → agent-scan](https://github.com/invariantlabs-ai/mcp-scan) | Invariant Labs (now Snyk) | Scan MCP servers/agents for tool poisoning etc. | 🟡 | Free |
| ⭐ | [picklescan](https://github.com/mmaitre314/picklescan) · [fickling](https://github.com/trailofbits/fickling) · [ModelScan](https://github.com/protectai/modelscan) | community / Trail of Bits / Protect AI | Detect malicious serialized models | 🟡 | Free |
| ⭐ | [Safetensors](https://huggingface.co/docs/safetensors/) · [Hub pickle scanning](https://huggingface.co/docs/hub/security-pickle) · [`torch.load` docs](https://docs.pytorch.org/docs/stable/generated/torch.load.html) (`weights_only`) | Hugging Face / PyTorch | Safe model formats | 🟢 | Free |
| 📘 | [ATLAS Arsenal](https://github.com/mitre-atlas/arsenal) | MITRE | CALDERA plugin for AI adversary emulation | 🔴 | Free |

## 9. Research blogs, disclosures & people to follow

| Source | Why |
|---|---|
| [Embrace The Red](https://embracethered.com/blog/) (Johann Rehberger) | Dozens of responsibly disclosed LLM-app exfiltration chains with full write-ups |
| [Simon Willison](https://simonwillison.net/series/prompt-injection/) | Analysis of every major injection disclosure |
| [Kai Greshake](https://greshake.github.io/) | Indirect prompt injection origin research |
| [Invariant Labs blog](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks) | MCP tool poisoning, GitHub MCP toxic flow |
| [Wiz Research](https://www.wiz.io/blog/tag/research) | AI infrastructure vulnerabilities (Probllama, DeepSeek DB, HF) |
| [JFrog Security Research](https://jfrog.com/blog/data-scientists-targeted-by-malicious-hugging-face-ml-models-with-silent-backdoor/) | Malicious models, AI library CVEs |
| [Oligo Security](https://www.oligo.security/blog/shadowray-attack-ai-workloads-actively-exploited-in-the-wild) | ShadowRay, MCP Inspector RCE |
| [PromptArmor](https://promptarmor.substack.com/p/data-exfiltration-from-slack-ai-via) | Slack AI / Writer exfiltration disclosures |
| [Lilian Weng](https://lilianweng.github.io/posts/2023-10-25-adv-attack-llm/) | Deep technical surveys |
| [NEW IMPORTANT INSTRUCTIONS (37C3 talk)](https://media.ccc.de/v/37c3-12292-new_important_instructions) | Rehberger's talk on real-world indirect injection |

## 10. Bug bounty, disclosure & severity

| Resource | Org | Note |
|---|---|---|
| [Google AI VRP rules](https://bughunters.google.com/about/rules/google-friends/ai-vulnerability-reward-program-rules) | Google | Read the in-scope impact categories and the out-of-scope list carefully. Content-only issues (jailbreaks, alignment problems, injections without a qualifying security impact) are listed as out of scope; reports must show a security impact category the rules name |
| [MSRC Copilot bounty](https://www.microsoft.com/en-us/msrc/bounty-ai) | Microsoft | AI bounty scope + severity classification for AI |
| [OpenAI on Bugcrowd](https://bugcrowd.com/openai) | OpenAI | Model-behaviour issues are generally out of scope; read before testing |
| [Model safety bug bounty](https://www.anthropic.com/news/model-safety-bug-bounty) | Anthropic | Invite-based universal-jailbreak program (read current status) |
| [huntr](https://huntr.com/) | Protect AI | Bounties for vulnerabilities in open-source AI/ML libraries |
| [0DIN](https://0din.ai/) | Mozilla | GenAI bug bounty / disclosure program |
| [CVSS v4.0](https://www.first.org/cvss/v4-0/) · [specification](https://www.first.org/cvss/v4.0/specification-document) | FIRST | Severity scoring |
| [OWASP AIVSS](https://aivss.owasp.org/) | OWASP | AI-specific severity extension |

## 11. Language note (Hindi)
CampusX covers ML and DL well in Hindi. I could not find Hindi AI-*security* courses of comparable quality that I could verify. Security material in this library is English-only; the Month 3–6 lessons explain every concept from first principles to compensate.
