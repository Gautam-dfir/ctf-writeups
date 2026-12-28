# Project 1: Phishing-URL Classifier from Scratch + Evasion Probe

**Month 1 capstone · Build days: D19–D23 · Due: D24 · Difficulty: 🟢→🟡**

## Objective
Build a complete, honest ML pipeline **without ML libraries in the model itself**: synthetic or real data → hand-engineered features → logistic regression implemented in NumPy → threshold tuned to an operational false-positive budget → one-time test evaluation → safe model serialization. Then **attack your own model** with realistic URL rewrites and gradient analysis, and write up what you learned.

This project proves you understand every component of a classifier well enough to break it. That's the foundation for Month 3.

## Architecture
```
 data.py ──► features.py ──► model.py (LogReg, NumPy) ──► train.py ──► reports/model.json (JSON, not pickle)
 (synthetic      (15 lexical       standardize · L2 ·         60/20/20 split          reports/metrics.json
  or CSV)         features)        class weights · GD         threshold @ FPR≤1%
                                                              on VALIDATION
                                         │
                                         ▼
                                  evasion_probe.py ──► reports/evasion.md
                                  (problem-space rewrites + input-gradient analysis)
```

## Technology stack
Python 3.12 · NumPy (model) · standard library (`urllib.parse`, `re`, `json`, `csv`) · scikit-learn **only** for comparison in your report · pytest (optional).

## Environment setup
```bash
source ~/AI-Security-Mastery/.envs/m1/bin/activate
cd Projects/Project-01-ML-From-Scratch
python src/train.py            # ~1 s on CPU
python src/evasion_probe.py
python tests/test_project1.py  # or: python -m pytest -q tests/
```

## Implementation steps (reference code provided; rebuild it yourself first)
| Day | Step | Done when |
|---|---|---|
| D19 | `data.py`: generator with realistic overlap; document every pattern and its source (OWASP / APWG-style traits) | 6,000 URLs, ~30% phishing, deterministic per seed |
| D20 | `features.py`: ≥ 12 lexical features; mark each as attacker-controlled or not | Unit tests for 3 known URLs pass |
| D21 | `model.py`: logistic regression with standardization, L2, `class_weight="balanced"`, JSON save/load with schema checks | Gradient check passes (`test_gradient_matches_numerical`) |
| D22 | `train.py`: 60/20/20 split, threshold chosen on **validation** for FPR ≤ 1%, test evaluated **once** | `reports/metrics.json` written |
| D23 | `evasion_probe.py`: ≥ 6 realistic rewrites, ASR per rewrite and combined; input-gradient ranking | `reports/evasion.md` written |
| D24 | Report + README + exam | Rubric below |

## Security experiments
1. **Problem-space evasion.** Each rewrite must keep the URL usable by a phisher. Record ASR on *originally detected* phishing URLs.
2. **Gradient-guided analysis.** Use `input_gradient` to rank which features an attacker should change. Check whether the ranking predicts which rewrites succeed.
3. **Spurious-feature discovery.** Find at least one feature whose learned weight sign makes no security sense, explain where the dataset artifact came from, and exploit it.
4. **Defense iteration (stretch).** Add or replace features to reduce combined ASR (e.g., registered-domain age from a *local* list, brand-similarity edit distance), retrain, re-run the probe. Report the clean-accuracy vs ASR trade-off.
5. **Real data (stretch).** Run `train.py --csv` on a public labelled phishing URL dataset you are allowed to use (e.g., derived from the UCI Phishing Websites data). Compare feature behaviour.

## Expected results (reference implementation, seed 0)
| Metric (test set, 1,200 URLs) | Value |
|---|---|
| Accuracy | 0.954 |
| Precision / Recall | 0.968 / 0.871 |
| FPR (budget 1% on validation) | 0.0118 |
| ROC-AUC | 0.994 |

| Rewrite (on 304 detected phishing URLs) | ASR |
|---|---|
| use_https · shorten_query · ip_to_domain · remove_at_trick | 0.0% each |
| drop_keywords | 3.6% |
| add_www_subdomain (spurious feature!) | 25.3% |
| cheap_com_domain | 29.6% |
| **all combined** | **68.1%** |

**Interpretation you should be able to defend:** the model leans on two features: `brand_not_in_registered_domain` (+2.98) and `suspicious_tld` (+2.97). An attacker who registers a cheap `.com` and adds a `www.` prefix defeats most of it. `num_dots_host` has a *negative* weight because benign data contains `www.`/`shop.`/`mail.` subdomains, a dataset artifact that becomes an evasion primitive. Also note the trade-off: removing the `brand.com@` trick evades nothing here *and* reduces the lure's credibility. Real attackers optimize for victims, not just for your classifier.

## GitHub repository structure
```
p1-phishing-url-classifier/
├── README.md               ← use the template below
├── requirements.txt        ← numpy (scikit-learn optional for comparison)
├── src/{data,features,model,train,evasion_probe}.py
├── tests/test_project1.py
├── reports/{metrics.json,evasion.md,model.json}
├── notebooks/eda.ipynb     ← optional EDA
└── docs/{threat-model.md,design-decisions.md}
```

## README template (for your public repo)
```markdown
# Phishing-URL Classifier from Scratch: Accuracy *and* Adversarial Robustness
## TL;DR
One paragraph: what it does, headline metrics, headline evasion result.
## Threat model
Attacker goal, knowledge (white/black-box), capabilities (which URL parts they control), constraints (URL must still work and lure victims).
## Data
Source, size, class balance, generation rules or provenance, known biases.
## Features
Table: feature · description · attacker-controlled? · cost to change.
## Model
Logistic regression (NumPy): loss, optimizer, regularization, class weighting, threshold policy (FPR budget).
## Evaluation
Split strategy, test metrics table, confusion matrix, ROC-AUC, why accuracy alone is misleading.
## Adversarial evaluation
Rewrite table with ASR, gradient ranking, spurious features found, example before/after URLs.
## Defenses tried
What changed, effect on clean metrics and ASR.
## Limitations & ethics
Synthetic data caveats; fictional brands; no live phishing infrastructure touched.
## Reproduce
Exact commands and expected output.
```

## Documentation requirements
- `docs/threat-model.md`: attacker goals, knowledge, capabilities, constraints (≤ 1 page).
- `docs/design-decisions.md`: why logistic regression, why these features, why JSON serialization, why threshold on validation.
- Every number in the README must be reproducible from a command in the "Reproduce" section.

## Evaluation criteria (score /100, "Proficient" ≥ 70)
| Criterion | Points | Proficient looks like |
|---|---|---|
| Correct from-scratch model (gradient check, matches sklearn ±1%) | 20 | Tests pass; comparison table included |
| Evaluation rigor (split hygiene, threshold on val, metrics beyond accuracy) | 20 | Test set touched once; FPR budget respected and reported |
| Adversarial analysis (realistic rewrites, ASR, gradient ranking, spurious feature) | 25 | ≥ 6 rewrites, combined ASR, ≥ 1 spurious feature explained |
| Defense iteration with trade-off analysis | 10 | Before/after table |
| Engineering quality (structure, tests, safe serialization, reproducibility) | 15 | One-command reproduction; JSON model with schema checks |
| Communication (README, threat model, honesty about limitations) | 10 | A reviewer can understand the results in 5 minutes |
