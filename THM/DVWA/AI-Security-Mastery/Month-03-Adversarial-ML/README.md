# Month 3: Adversarial Machine Learning

> **Build status:** the syllabus below is final; detailed daily lessons (17-section format), labs, quizzes and the monthly exam are produced in **Batch 3** (see [MANIFEST](../MANIFEST.md)).

**Prerequisite:** Gate G2; PyTorch training loop and input gradients (Weeks 5, 9) · see [Prerequisites.md](../Prerequisites.md).  
**Project:** [P3](../Projects/Project-03-Adversarial-ML-Lab.md) · **Gate:** G3 Adversarial ML practitioner: Month-3 exam, P3 robustness report with ε-curves and an adaptive-attack check

## Weekly outcomes

| Week | Theme | Core outcomes | Labs / platforms | Deliverable |
|---|---|---|---|---|
| 9 | AI threat modeling, adversarial examples, FGSM/PGD/C&W | Attacker models; Lp threat models; derive and implement FGSM/PGD; run C&W | PyTorch, ART, Foolbox | Accuracy-vs-ε robustness curve |
| 10 | Black-box attacks, transferability, robust training & evaluation | Transfer attacks; decision-based attacks; adversarial training; obfuscated gradients; AutoAttack | ART, torchattacks, RobustBench | Robust vs standard model comparison |
| 11 | Poisoning & backdoors | Label flipping; clean-label poisoning; BadNets; activation-clustering detection; LLM poisoning research | ART poisoning modules | Backdoored model + detector |
| 12 | Extraction, membership inference, inversion, privacy | Model stealing; shadow-model and LiRA MIAs; inversion; memorization; DP basics | ML Privacy Meter, ART, **P3** | **P3** adversarial attack & defense lab |

## Day-by-day syllabus

**Week 9: Threat modeling & evasion**
- D49 AI threat modeling: assets, goals, knowledge (white/gray/black-box), capabilities; training vs inference time; Microsoft ML failure modes; ATLAS overview
- D50 Adversarial examples: linearity hypothesis, Lp balls, perturbation budgets
- D51 FGSM: derivation and from-scratch implementation
- D52 PGD: iterative attack, projection, random restarts, targeted vs untargeted
- D53 Carlini–Wagner L2: optimization formulation, confidence parameter; ART/Foolbox usage
- D54 Review · Quiz 9 · Challenge: accuracy-vs-ε curves for FGSM and PGD

**Week 10: Black-box attacks & robustness**
- D55 Transferability and surrogate models
- D56 Score-based and decision-based black-box attacks (Boundary, HopSkipJump); query budgets
- D57 Adversarial training (Madry) and its costs
- D58 Honest robustness evaluation: obfuscated gradients, adaptive attacks, AutoAttack, RobustBench
- D59 Toolchain day: ART vs Foolbox vs CleverHans vs torchattacks; NLP attacks with TextAttack
- D60 Review · Quiz 10 · Challenge: break a "defended" model that uses gradient masking

**Week 11: Poisoning & backdoors**
- D61 Data poisoning: availability vs integrity; label flipping
- D62 Targeted clean-label poisoning; poisoning web-scale datasets
- D63 Backdoors: BadNets triggers end-to-end
- D64 Backdoor detection: activation clustering, spectral signatures; limitations
- D65 Poisoning in the LLM era: sleeper agents, near-constant poison counts, fine-tuning risks
- D66 Review · Quiz 11 · Challenge: plant and detect a backdoor

**Week 12: Extraction & privacy**
- D67 Model extraction: equation solving, Knockoff Nets, distillation; fidelity vs accuracy
- D68 Membership inference: shadow models, LiRA, the overfitting link
- D69 Model inversion & attribute inference
- D70 Training-data extraction from language models; canaries and memorization
- D71 Defenses: differential privacy (DP-SGD intuition), output hardening, rate limits, monitoring
- D72 Month-3 exam · Project 3 delivery

## Where to start before the lessons are published
Use the ⭐ resources tagged for these weeks in the [Resource Library](../Resource-Library/README.md) and the papers for these weeks in the [reading program](../Research-Papers/README.md). Follow the [lab rules of engagement](../Practical-Labs/README.md#lab-rules-of-engagement-read-once-follow-always).
