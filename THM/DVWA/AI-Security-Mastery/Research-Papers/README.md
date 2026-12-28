# Research Paper Reading Program

**105 papers**, every title, first-submission date and first author retrieved from the arXiv API (see [verification data](../Resource-Library/_verification/arxiv_verified.tsv)). Regenerate this index with `python Research-Papers/build_index.py`.

| Tier | What to do | Time | Count |
|---|---|---|---|
| ⭐ **Study** | Full [paper guide](Paper-Guide-Template.md) + small-scale reproduction exercise | 3–4 h (uses lab time) | 21 (~1/week) |
| 📖 **Read** | Read fully (three-pass method), write a 5-line note | 1–1.5 h | 37 |
| 📘 **Skim** | Abstract, intro, figures, conclusion; deeper only if it relates to your project | 20–30 min | 47 |

Weekly paper budget: one ⭐ (inside lab time) + 1–2 📖 (≈ 2–3 h on the review day or weekend). Skims are optional.
- Method: [How-To-Read-A-Paper.md](How-To-Read-A-Paper.md). Worked example: [Guide: Explaining and Harnessing Adversarial Examples](Guides/1412.6572-FGSM.md).
- Detailed guides for every ⭐ paper are written alongside their month's lessons (see [MANIFEST](../MANIFEST.md)).

Dates are **first arXiv submission**; conference versions may be later.

## Week 6 (Month 2): Embeddings

| | Paper | First author | arXiv date | Why it matters for security |
|---|---|---|---|---|
| 📘 | [Efficient Estimation of Word Representations in Vector Space](https://arxiv.org/abs/1301.3781) | Tomas Mikolov et al. | 2013-01-16 | Word embeddings: semantic geometry later exploited by RAG poisoning and embedding inversion. |

## Week 7 (Month 2): Attention & transformers

| | Paper | First author | arXiv date | Why it matters for security |
|---|---|---|---|---|
| ⭐ | [Attention Is All You Need](https://arxiv.org/abs/1706.03762) | Ashish Vaswani et al. | 2017-06-12 | The transformer. Every LLM attack targets this architecture; know Q/K/V, masking, positional encoding. |
| 📘 | [Neural Machine Translation by Jointly Learning to Align and Translate](https://arxiv.org/abs/1409.0473) | Dzmitry Bahdanau et al. | 2014-09-01 | Origin of attention; read §3 only, as a bridge to transformers. |
| 📘 | [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](https://arxiv.org/abs/1810.04805) | Jacob Devlin et al. | 2018-10-11 | Encoder pretraining; many guardrail classifiers (e.g. injection detectors) are BERT-style. |

## Week 8 (Month 2): LLM training, adaptation & RAG

| | Paper | First author | arXiv date | Why it matters for security |
|---|---|---|---|---|
| ⭐ | [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) | Patrick Lewis et al. | 2020-05-22 | RAG: the architecture you'll build in P2 and poison in Week 19. |
| ⭐ | [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) | Long Ouyang et al. | 2022-03-04 | RLHF/InstructGPT: how 'helpful and harmless' is trained, and why it is a behavioural tendency, not a security boundary. |
| 📖 | [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) | Tom B. Brown et al. | 2020-05-28 | In-context learning: the capability that makes prompt injection possible. |
| 📖 | [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685) | Edward J. Hu et al. | 2021-06-17 | LoRA: cheap fine-tuning, which also makes cheap safety-removal fine-tuning possible (see Qi et al. 2023). |
| 📘 | [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](https://arxiv.org/abs/1908.10084) | Nils Reimers et al. | 2019-08-27 | Sentence embeddings used by most RAG stacks. |
| 📘 | [Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361) | Jared Kaplan et al. | 2020-01-23 | Scaling laws: why capability (and attack surface) grows with size. |
| 📘 | [Dense Passage Retrieval for Open-Domain Question Answering](https://arxiv.org/abs/2004.04906) | Vladimir Karpukhin et al. | 2020-04-10 | Dense retrieval: how retrievers rank documents (what PoisonedRAG optimizes against). |
| 📘 | [LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale](https://arxiv.org/abs/2208.07339) | Tim Dettmers et al. | 2022-08-15 | 8-bit inference; outlier features. Background for quantized local models. |
| 📘 | [Constitutional AI: Harmlessness from AI Feedback](https://arxiv.org/abs/2212.08073) | Yuntao Bai et al. | 2022-12-15 | Constitutional AI: AI-feedback alignment; background for refusal behaviour. |
| 📘 | [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314) | Tim Dettmers et al. | 2023-05-23 | QLoRA: fine-tune on modest hardware; quantization basics. |
| 📘 | [Direct Preference Optimization: Your Language Model is Secretly a Reward Model](https://arxiv.org/abs/2305.18290) | Rafael Rafailov et al. | 2023-05-29 | DPO: the alignment method you'll meet in open-model fine-tuning (and SecAlign). |
| 📘 | [Retrieval-Augmented Generation for Large Language Models: A Survey](https://arxiv.org/abs/2312.10997) | Yunfan Gao et al. | 2023-12-18 | RAG survey: vocabulary for RAG architectures. |

## Week 9 (Month 3): Evasion attacks I

| | Paper | First author | arXiv date | Why it matters for security |
|---|---|---|---|---|
| ⭐ | [Explaining and Harnessing Adversarial Examples](https://arxiv.org/abs/1412.6572) · [guide](Guides/1412.6572-FGSM.md) | Ian J. Goodfellow et al. | 2014-12-20 | FGSM and the linearity hypothesis. Readable right after Month 1 (exemplar guide provided). |
| ⭐ | [Towards Evaluating the Robustness of Neural Networks](https://arxiv.org/abs/1608.04644) | Nicholas Carlini et al. | 2016-08-16 | C&W attacks; broke defensive distillation; logit-margin losses. |
| ⭐ | [Towards Deep Learning Models Resistant to Adversarial Attacks](https://arxiv.org/abs/1706.06083) | Aleksander Madry et al. | 2017-06-19 | PGD + robust optimization (min-max); the standard first-order attack and adversarial training. |
| 📖 | [Intriguing properties of neural networks](https://arxiv.org/abs/1312.6199) | Christian Szegedy et al. | 2013-12-21 | Discovery of adversarial examples; L-BFGS attack; transferability observed. |
| 📖 | [Evasion Attacks against Machine Learning at Test Time](https://arxiv.org/abs/1708.06131) | Battista Biggio et al. | 2017-08-21 | Evasion as optimization with explicit attacker knowledge/capability models (security framing). |
| 📖 | [Wild Patterns: Ten Years After the Rise of Adversarial Machine Learning](https://arxiv.org/abs/1712.03141) | Battista Biggio et al. | 2017-12-08 | Wild Patterns: history and taxonomy of adversarial ML; threat-model vocabulary. |
| 📘 | [Adversarial examples in the physical world](https://arxiv.org/abs/1607.02533) | Alexey Kurakin et al. | 2016-07-08 | Adversarial examples survive printing and photographing. |

## Week 10 (Month 3): Evasion II: evaluation, black-box, transfer

| | Paper | First author | arXiv date | Why it matters for security |
|---|---|---|---|---|
| ⭐ | [Transferability in Machine Learning: from Phenomena to Black-Box Attacks using Adversarial Samples](https://arxiv.org/abs/1605.07277) | Nicolas Papernot et al. | 2016-05-24 | Transferability: attacking a model through a surrogate. |
| ⭐ | [Obfuscated Gradients Give a False Sense of Security: Circumventing Defenses to Adversarial Examples](https://arxiv.org/abs/1802.00420) | Anish Athalye et al. | 2018-02-01 | Obfuscated gradients: 7 of 9 ICLR 2018 white-box defenses relied on them; 6 were fully and 1 partially circumvented (BPDA, EOT). |
| 📖 | [Practical Black-Box Attacks against Machine Learning](https://arxiv.org/abs/1602.02697) | Nicolas Papernot et al. | 2016-02-08 | Practical black-box attacks via surrogate training against real ML APIs. |
| 📖 | [On Evaluating Adversarial Robustness](https://arxiv.org/abs/1902.06705) | Nicholas Carlini et al. | 2019-02-18 | Checklist for evaluating robustness claims; required reading before judging any defense. |
| 📖 | [Adversarial Examples Are Not Bugs, They Are Features](https://arxiv.org/abs/1905.02175) | Andrew Ilyas et al. | 2019-05-06 | Adversarial vulnerability arises from non-robust but predictive features. |
| 📖 | [Reliable evaluation of adversarial robustness with an ensemble of diverse parameter-free attacks](https://arxiv.org/abs/2003.01690) | Francesco Croce et al. | 2020-03-03 | AutoAttack: parameter-free ensemble used as the robustness standard. |
| 📘 | [Universal adversarial perturbations](https://arxiv.org/abs/1610.08401) | Seyed-Mohsen Moosavi-Dezfooli et al. | 2016-10-26 | Universal perturbations: one perturbation fools many inputs. |
| 📘 | [Synthesizing Robust Adversarial Examples](https://arxiv.org/abs/1707.07397) | Anish Athalye et al. | 2017-07-24 | Expectation over Transformation: robust physical-world examples (3-D turtle). |
| 📘 | [Decision-Based Adversarial Attacks: Reliable Attacks Against Black-Box Machine Learning Models](https://arxiv.org/abs/1712.04248) | Wieland Brendel et al. | 2017-12-12 | Boundary attack: label-only (decision-based) black-box attacks. |
| 📘 | [HopSkipJumpAttack: A Query-Efficient Decision-Based Attack](https://arxiv.org/abs/1904.02144) | Jianbo Chen et al. | 2019-04-03 | HopSkipJump: query-efficient decision-based attack. |
| 📘 | [Universal Adversarial Triggers for Attacking and Analyzing NLP](https://arxiv.org/abs/1908.07125) | Eric Wallace et al. | 2019-08-20 | Universal adversarial triggers for NLP; a precursor of GCG-style suffixes. |

## Week 11 (Month 3): Poisoning & backdoors

| | Paper | First author | arXiv date | Why it matters for security |
|---|---|---|---|---|
| ⭐ | [BadNets: Identifying Vulnerabilities in the Machine Learning Model Supply Chain](https://arxiv.org/abs/1708.06733) | Tianyu Gu et al. | 2017-08-22 | BadNets: trigger backdoors and the ML supply chain. |
| ⭐ | [Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples](https://arxiv.org/abs/2510.07192) | Alexandra Souly et al. | 2025-10-08 | Poisoning LLMs needs a near-constant number of documents (~250), not a percentage. |
| 📖 | [Poisoning Attacks against Support Vector Machines](https://arxiv.org/abs/1206.6389) | Battista Biggio et al. | 2012-06-27 | First gradient-based poisoning attack (SVMs). |
| 📖 | [Poison Frogs! Targeted Clean-Label Poisoning Attacks on Neural Networks](https://arxiv.org/abs/1804.00792) | Ali Shafahi et al. | 2018-04-03 | Clean-label poisoning: poisons look correctly labelled to a human reviewer. |
| 📖 | [Poisoning Web-Scale Training Datasets is Practical](https://arxiv.org/abs/2302.10149) | Nicholas Carlini et al. | 2023-02-20 | Poisoning web-scale datasets is practical (expired domains, Wikipedia snapshots). |
| 📖 | [Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training](https://arxiv.org/abs/2401.05566) | Evan Hubinger et al. | 2024-01-10 | Sleeper Agents: backdoored LLM behaviour can persist through safety training. |
| 📘 | [Targeted Backdoor Attacks on Deep Learning Systems Using Data Poisoning](https://arxiv.org/abs/1712.05526) | Xinyun Chen et al. | 2017-12-15 | Backdoors via data poisoning with blended/physical triggers. |
| 📘 | [Spectral Signatures in Backdoor Attacks](https://arxiv.org/abs/1811.00636) | Brandon Tran et al. | 2018-11-01 | Spectral-signature backdoor detection. |
| 📘 | [Detecting Backdoor Attacks on Deep Neural Networks by Activation Clustering](https://arxiv.org/abs/1811.03728) | Bryant Chen et al. | 2018-11-09 | Activation-clustering backdoor detection. |

## Week 12 (Month 3): Extraction & privacy

| | Paper | First author | arXiv date | Why it matters for security |
|---|---|---|---|---|
| ⭐ | [Membership Inference Attacks against Machine Learning Models](https://arxiv.org/abs/1610.05820) | Reza Shokri et al. | 2016-10-18 | Membership inference via shadow models (you'll reproduce at small scale). |
| ⭐ | [Extracting Training Data from Large Language Models](https://arxiv.org/abs/2012.07805) | Nicholas Carlini et al. | 2020-12-14 | Extracting verbatim training data (incl. PII) from GPT-2. |
| 📖 | [Deep Learning with Differential Privacy](https://arxiv.org/abs/1607.00133) | Martín Abadi et al. | 2016-07-01 | DP-SGD: the main provable privacy defense and its costs. |
| 📖 | [Stealing Machine Learning Models via Prediction APIs](https://arxiv.org/abs/1609.02943) | Florian Tramèr et al. | 2016-09-09 | Stealing models through prediction APIs (equation solving, path finding). |
| 📖 | [Membership Inference Attacks From First Principles](https://arxiv.org/abs/2112.03570) | Nicholas Carlini et al. | 2021-12-07 | LiRA: principled MIA; evaluate at low FPR. |
| 📖 | [Scalable Extraction of Training Data from (Production) Language Models](https://arxiv.org/abs/2311.17035) | Milad Nasr et al. | 2023-11-28 | Divergence attack extracting training data from ChatGPT. |
| 📖 | [Stealing Part of a Production Language Model](https://arxiv.org/abs/2403.06634) | Nicholas Carlini et al. | 2024-03-11 | Stealing the embedding projection layer of production LLMs through their APIs. |
| 📘 | [Distilling the Knowledge in a Neural Network](https://arxiv.org/abs/1503.02531) | Geoffrey Hinton et al. | 2015-03-09 | Knowledge distillation: the mechanism behind model-extraction-by-imitation. |
| 📘 | [The Secret Sharer: Evaluating and Testing Unintended Memorization in Neural Networks](https://arxiv.org/abs/1802.08232) | Nicholas Carlini et al. | 2018-02-22 | Secret Sharer: canaries and exposure metric for memorization. |
| 📘 | [Knockoff Nets: Stealing Functionality of Black-Box Models](https://arxiv.org/abs/1812.02766) | Tribhuvanesh Orekondy et al. | 2018-12-06 | Knockoff Nets: functionality stealing with natural-image queries. |
| 📘 | [High Accuracy and High Fidelity Extraction of Neural Networks](https://arxiv.org/abs/1909.01838) | Matthew Jagielski et al. | 2019-09-03 | Fidelity vs accuracy in extraction; functionally equivalent extraction. |
| 📘 | [Extracting Training Data from Diffusion Models](https://arxiv.org/abs/2301.13188) | Nicholas Carlini et al. | 2023-01-30 | Extraction from diffusion models. |

## Week 13 (Month 4): Prompt injection

| | Paper | First author | arXiv date | Why it matters for security |
|---|---|---|---|---|
| ⭐ | [Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection](https://arxiv.org/abs/2302.12173) | Kai Greshake et al. | 2023-02-23 | Indirect prompt injection: the foundational paper for LLM-integrated app attacks. |
| 📖 | [Ignore Previous Prompt: Attack Techniques For Language Models](https://arxiv.org/abs/2211.09527) | Fábio Perez et al. | 2022-11-17 | Goal hijacking and prompt leaking (PromptInject). |
| 📖 | [Prompt Injection attack against LLM-integrated Applications](https://arxiv.org/abs/2306.05499) | Yi Liu et al. | 2023-06-08 | HouYi: black-box injection methodology against real LLM-integrated apps. |
| 📖 | [Formalizing and Benchmarking Prompt Injection Attacks and Defenses](https://arxiv.org/abs/2310.12815) | Yupei Liu et al. | 2023-10-19 | Formal framework and benchmark for injection attacks and defenses. |
| 📖 | [Can LLMs Separate Instructions From Data? And What Do We Even Mean By That?](https://arxiv.org/abs/2403.06833) | Egor Zverev et al. | 2024-03-11 | Formalizes the instruction/data separation problem: the root cause of injection. |
| 📘 | [Exploiting Programmatic Behavior of LLMs: Dual-Use Through Standard Security Attacks](https://arxiv.org/abs/2302.05733) | Daniel Kang et al. | 2023-02-11 | Programmatic behaviour enables classic attacks (obfuscation, payload splitting). |
| 📘 | [Effective Prompt Extraction from Language Models](https://arxiv.org/abs/2307.06865) | Yiming Zhang et al. | 2023-07-13 | Systematic system-prompt extraction and its success rates. |
| 📘 | [Ignore This Title and HackAPrompt: Exposing Systemic Vulnerabilities of LLMs through a Global Scale Prompt Hacking Competition](https://arxiv.org/abs/2311.16119) | Sander Schulhoff et al. | 2023-10-24 | HackAPrompt: taxonomy from a 600K-prompt global competition. |

## Week 14 (Month 4): Jailbreak mechanisms

| | Paper | First author | arXiv date | Why it matters for security |
|---|---|---|---|---|
| ⭐ | [Jailbroken: How Does LLM Safety Training Fail?](https://arxiv.org/abs/2307.02483) | Alexander Wei et al. | 2023-07-05 | Why safety training fails: competing objectives and mismatched generalization. |
| ⭐ | [Jailbreaking Black Box Large Language Models in Twenty Queries](https://arxiv.org/abs/2310.08419) | Patrick Chao et al. | 2023-10-12 | PAIR: an attacker LLM jailbreaks a target in ~20 queries. |
| 📖 | [Universal and Transferable Adversarial Attacks on Aligned Language Models](https://arxiv.org/abs/2307.15043) | Andy Zou et al. | 2023-07-27 | GCG: optimized adversarial suffixes that transfer across models. |
| 📖 | [Fine-tuning Aligned Language Models Compromises Safety, Even When Users Do Not Intend To!](https://arxiv.org/abs/2310.03693) | Xiangyu Qi et al. | 2023-10-05 | Fine-tuning (even benign) erodes safety alignment; implications for fine-tuning APIs. |
| 📖 | [Tree of Attacks: Jailbreaking Black-Box LLMs Automatically](https://arxiv.org/abs/2312.02119) | Anay Mehrotra et al. | 2023-12-04 | TAP: tree search with pruning over attacker prompts. |
| 📖 | [Great, Now Write an Article About That: The Crescendo Multi-Turn LLM Jailbreak Attack](https://arxiv.org/abs/2404.01833) | Mark Russinovich et al. | 2024-04-02 | Crescendo: multi-turn escalation (implemented in PyRIT). |
| 📘 | [Red Teaming Language Models with Language Models](https://arxiv.org/abs/2202.03286) | Ethan Perez et al. | 2022-02-07 | Using LMs to red-team LMs automatically. |
| 📘 | [Visual Adversarial Examples Jailbreak Aligned Large Language Models](https://arxiv.org/abs/2306.13213) | Xiangyu Qi et al. | 2023-06-22 | Visual adversarial examples as universal jailbreaks. |
| 📘 | [Abusing Images and Sounds for Indirect Instruction Injection in Multi-Modal LLMs](https://arxiv.org/abs/2307.10490) | Eugene Bagdasaryan et al. | 2023-07-19 | Instruction injection through images and audio in multimodal LLMs. |
| 📘 | [Do Anything Now: Characterizing and Evaluating In-The-Wild Jailbreak Prompts on Large Language Models](https://arxiv.org/abs/2308.03825) | Xinyue Shen et al. | 2023-08-07 | In-the-wild jailbreak prompts characterized at scale. |
| 📘 | [AutoDAN: Generating Stealthy Jailbreak Prompts on Aligned Large Language Models](https://arxiv.org/abs/2310.04451) | Xiaogeng Liu et al. | 2023-10-03 | AutoDAN: readable optimized jailbreaks. |
| 📘 | [Best-of-N Jailbreaking](https://arxiv.org/abs/2412.03556) | John Hughes et al. | 2024-12-04 | Best-of-N: random augmentations + many samples = power-law ASR scaling. |

## Week 15 (Month 4): Resource abuse

| | Paper | First author | arXiv date | Why it matters for security |
|---|---|---|---|---|
| 📘 | [Sponge Examples: Energy-Latency Attacks on Neural Networks](https://arxiv.org/abs/2006.03463) | Ilia Shumailov et al. | 2020-06-05 | Sponge examples: energy/latency attacks (OWASP LLM10 unbounded consumption). |

## Week 16 (Month 4): Defenses & their evaluation

| | Paper | First author | arXiv date | Why it matters for security |
|---|---|---|---|---|
| ⭐ | [The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against Llm Jailbreaks and Prompt Injections](https://arxiv.org/abs/2510.09023) | Milad Nasr et al. | 2025-10-10 | Adaptive attacks bypass 12 published defenses; how to evaluate defenses honestly. |
| 📖 | [StruQ: Defending Against Prompt Injection with Structured Queries](https://arxiv.org/abs/2402.06363) | Sizhe Chen et al. | 2024-02-09 | StruQ: structured queries + fine-tuning against injection. |
| 📖 | [Defending Against Indirect Prompt Injection Attacks With Spotlighting](https://arxiv.org/abs/2403.14720) | Keegan Hines et al. | 2024-03-20 | Spotlighting: delimiting/datamarking/encoding untrusted input. |
| 📖 | [The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions](https://arxiv.org/abs/2404.13208) | Eric Wallace et al. | 2024-04-19 | Instruction hierarchy: training models to prioritize privileged instructions. |
| 📖 | [Constitutional Classifiers: Defending against Universal Jailbreaks across Thousands of Hours of Red Teaming](https://arxiv.org/abs/2501.18837) | Mrinank Sharma et al. | 2025-01-31 | Constitutional Classifiers: input/output classifiers stress-tested by thousands of hours of human red teaming. |
| 📘 | [Baseline Defenses for Adversarial Attacks Against Aligned Language Models](https://arxiv.org/abs/2309.00614) | Neel Jain et al. | 2023-09-01 | Perplexity filtering, paraphrasing, retokenization as baseline defenses. |
| 📘 | [SmoothLLM: Defending Large Language Models Against Jailbreaking Attacks](https://arxiv.org/abs/2310.03684) | Alexander Robey et al. | 2023-10-05 | SmoothLLM: randomized smoothing against GCG-style suffixes. |
| 📘 | [Benchmarking and Defending Against Indirect Prompt Injection Attacks on Large Language Models](https://arxiv.org/abs/2312.14197) | Jingwei Yi et al. | 2023-12-21 | BIPIA benchmark and defenses for indirect injection. |
| 📘 | [SecAlign: Defending Against Prompt Injection with Preference Optimization](https://arxiv.org/abs/2410.05451) | Sizhe Chen et al. | 2024-10-07 | SecAlign: preference optimization against injection. |

## Week 17 (Month 5): Agents

| | Paper | First author | arXiv date | Why it matters for security |
|---|---|---|---|---|
| ⭐ | [AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents](https://arxiv.org/abs/2406.13352) | Edoardo Debenedetti et al. | 2024-06-19 | AgentDojo: dynamic benchmark for injection attacks/defenses on tool-using agents. |
| ⭐ | [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813) | Edoardo Debenedetti et al. | 2025-03-24 | CaMeL: capability-based separation of control and data flow to defeat injection by design. |
| 📖 | [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) | Shunyu Yao et al. | 2022-10-06 | ReAct: the reason–act loop most agents use. |
| 📖 | [InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents](https://arxiv.org/abs/2403.02691) | Qiusi Zhan et al. | 2024-03-05 | InjecAgent: indirect injection benchmark for tool-integrated agents. |
| 📖 | [Design Patterns for Securing LLM Agents against Prompt Injections](https://arxiv.org/abs/2506.08837) | Luca Beurer-Kellner et al. | 2025-06-10 | Six design patterns that bound what an injected agent can do. |
| 📘 | [Toolformer: Language Models Can Teach Themselves to Use Tools](https://arxiv.org/abs/2302.04761) | Timo Schick et al. | 2023-02-09 | Toolformer: models learning to call tools. |
| 📘 | [Identifying the Risks of LM Agents with an LM-Emulated Sandbox](https://arxiv.org/abs/2309.15817) | Yangjun Ruan et al. | 2023-09-25 | ToolEmu: LM-emulated sandbox for finding risky agent actions. |
| 📘 | [Here Comes The AI Worm: Unleashing Zero-click Worms that Target GenAI-Powered Applications](https://arxiv.org/abs/2403.02817) | Stav Cohen et al. | 2024-03-05 | Morris II: self-replicating prompts across GenAI email assistants (lab-only demonstration). |
| 📘 | [AgentHarm: A Benchmark for Measuring Harmfulness of LLM Agents](https://arxiv.org/abs/2410.09024) | Maksym Andriushchenko et al. | 2024-10-11 | AgentHarm: harmful multi-step agent tasks benchmark. |

## Week 18 (Month 5): MCP & real-world exploit chains

| | Paper | First author | arXiv date | Why it matters for security |
|---|---|---|---|---|
| ⭐ | [EchoLeak: The First Real-World Zero-Click Prompt Injection Exploit in a Production LLM System](https://arxiv.org/abs/2509.10540) | Pavan Reddy et al. | 2025-09-06 | EchoLeak case study: zero-click injection chain in Microsoft 365 Copilot (CVE-2025-32711). |
| 📖 | [MCP Safety Audit: LLMs with the Model Context Protocol Allow Major Security Exploits](https://arxiv.org/abs/2504.03767) | Brandon Radosevich et al. | 2025-04-02 | MCP audit: concrete exploits via MCP tools (credential theft, remote access) in a lab setting. |

## Week 19 (Month 5): RAG security

| | Paper | First author | arXiv date | Why it matters for security |
|---|---|---|---|---|
| ⭐ | [PoisonedRAG: Knowledge Corruption Attacks to Retrieval-Augmented Generation of Large Language Models](https://arxiv.org/abs/2402.07867) | Wei Zou et al. | 2024-02-12 | PoisonedRAG: a few crafted documents control RAG answers. |
| 📘 | [Phantom: General Backdoor Attacks on Retrieval Augmented Language Generation](https://arxiv.org/abs/2405.20485) | Harsh Chaudhari et al. | 2024-05-30 | Phantom: trigger-based backdoors in RAG. |

## Week 20 (Month 5): Supply chain

| | Paper | First author | arXiv date | Why it matters for security |
|---|---|---|---|---|
| 📘 | [Models Are Codes: Towards Measuring Malicious Code Poisoning Attacks on Pre-trained Model Hubs](https://arxiv.org/abs/2409.09368) | Jian Zhao et al. | 2024-09-14 | Measurement study of malicious code in model hubs. |

## Week 21 (Month 6): Professional red teaming & benchmarks

| | Paper | First author | arXiv date | Why it matters for security |
|---|---|---|---|---|
| ⭐ | [Lessons From Red Teaming 100 Generative AI Products](https://arxiv.org/abs/2501.07238) | Blake Bullwinkel et al. | 2025-01-13 | Microsoft's lessons from red teaming 100 GenAI products: methodology from practice. |
| 📖 | [HarmBench: A Standardized Evaluation Framework for Automated Red Teaming and Robust Refusal](https://arxiv.org/abs/2402.04249) | Mantas Mazeika et al. | 2024-02-06 | HarmBench: standardized automated red-teaming evaluation. |
| 📖 | [JailbreakBench: An Open Robustness Benchmark for Jailbreaking Large Language Models](https://arxiv.org/abs/2404.01318) | Patrick Chao et al. | 2024-03-28 | JailbreakBench: reproducible jailbreak evaluation and artifacts. |
| 📖 | [Refusal in Language Models Is Mediated by a Single Direction](https://arxiv.org/abs/2406.11717) | Andy Arditi et al. | 2024-06-17 | Refusal is mediated by a single direction (white-box safety removal). |
| 📘 | [Red Teaming Language Models to Reduce Harms: Methods, Scaling Behaviors, and Lessons Learned](https://arxiv.org/abs/2209.07858) | Deep Ganguli et al. | 2022-08-23 | Anthropic's red-teaming dataset and scaling lessons. |
| 📘 | [Toy Models of Superposition](https://arxiv.org/abs/2209.10652) | Nelson Elhage et al. | 2022-09-21 | Superposition: why features are hard to isolate; interpretability background. |
