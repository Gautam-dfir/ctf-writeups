# Week 1: AI Landscape, Python for ML, Linear Algebra

**Goal:** speak the vocabulary of ML precisely, manipulate data as arrays, and understand the geometry (dot products, norms, matrices) that every model and every evasion attack is built on.

| Day | Lesson | Lab | Time |
|---|---|---|---|
| 1 | [AI vs ML vs DL vs GenAI; lifecycle as attack surface](Day-01-AI-ML-DL-GenAI-and-the-ML-Lifecycle.md) | `d01_rules_vs_learning.py` | 2h40 |
| 2 | [NumPy: arrays, vectorization, broadcasting](Day-02-Python-for-ML-NumPy.md) | `d02_numpy_vectorization.py` | 2h45 |
| 3 | [Pandas & Matplotlib: datasets, features, labels](Day-03-Pandas-Matplotlib-Datasets-Features-Labels.md) | `d03_security_log_eda.py` | 2h55 |
| 4 | [Vectors, dot products, norms → perturbation budgets](Day-04-Vectors-Dot-Products-Norms.md) | `d04_vectors_norms.py` | 3h15 |
| 5 | [Matrices as model layers](Day-05-Matrices-as-Model-Layers.md) | `d05_matrices_as_layers.py` | 2h50 |
| 6 | [Review, quiz, challenge](Day-06-Week-1-Review.md) | `challenge_w1.py` | 2h30 |

**Skip test (fast track):** if you can already answer quiz questions 1–10 *and* pass `challenge_w1.py` within 60 minutes, compress this week to 2 days (Day 1 + Day 4).

---

## Weekly quiz (pass ≥ 8/10)

1. Place these in a nested hierarchy and give one example each: Generative AI, AI, Deep Learning, ML.
2. In ML, "data + answers → rules". Name one attack that exploits the *answers* (labels) and the lifecycle stage it targets.
3. What is the shape of `X.mean(axis=0)` for `X` of shape `(1000, 20)`, and what does it represent?
4. Do shapes `(16, 1)` and `(5,)` broadcast? Result shape?
5. Compute the L0, L1, L2 and L∞ norms of δ = (0, 3, −4).
6. For a linear scorer w · x with w = (2, −1, 0.5), what perturbation δ with ‖δ‖∞ ≤ 0.1 maximally *increases* the score, and by how much?
7. Why does that maximal increase tend to grow with the input dimension?
8. `W` has shape `(10, 512)`. What does `W @ x` represent if `x` is a 512-dim feature vector? How many parameters does the layer (with bias) have?
9. Why is a model API that returns full probability vectors more vulnerable to extraction than one returning only a label?
10. Your training data has 2 positives among 302 examples. A model predicts "negative" for everything. What is its accuracy, and why is that number misleading?

<details><summary>Answers</summary>

1. AI ⊃ ML ⊃ DL ⊃ (most) GenAI. E.g. AI: chess search engine; ML: decision tree; DL: CNN image classifier; GenAI: an LLM.
2. Label flipping / data poisoning at the data collection & labelling stage.
3. `(20,)`: the mean of each feature (column).
4. Yes → `(16, 5)`.
5. L0 = 2, L1 = 7, L2 = 5, L∞ = 4.
6. δ = 0.1·sign(w) = (0.1, −0.1, 0.1); increase = 0.1·(2 + 1 + 0.5) = 0.35.
7. The increase is ε‖w‖₁, a sum over all d coordinates, so it grows roughly linearly with d, while a random perturbation's effect grows only ~√d.
8. 10 scores (one per output/class); 10·512 + 10 = 5,130 parameters.
9. Real-valued outputs give many equations' worth of information per query, so far fewer queries are needed to solve for (or imitate) the parameters.
10. 300/302 ≈ 99.3%. Misleading because it catches zero attacks; with heavy imbalance you need recall/precision (Day 20).
</details>

---

## Weekly practical challenge

**File:** [`labs/challenge_w1.py`](labs/challenge_w1.py). Implement `zscore`, `lp_norms`, `worst_case_linf`, `cosine_topk`, `ip_features`, all vectorized.

**Acceptance criteria**
- `python challenge_w1.py` prints **PASS** for all five functions.
- No Python `for`/`while` loops over data rows or elements (code review yourself).
- Each function has a docstring with input/output shapes.

**Stretch:** add `lp_norms` support for `p=0.5` (a quasi-norm) and explain in a comment why it is not a true norm (it violates the triangle inequality).

Reference solution: `labs/solutions/challenge_w1_solution.py` (open only after a serious attempt).

---

## Week 1 notes checklist
- [ ] `notes/day01.md`: lifecycle attack points
- [ ] `notes/day03_eda.md`: EDA report
- [ ] `notes/day04.md`: why imperceptible perturbations are possible
- [ ] `linear_layer.py`: your `LinearLayer` class (reused on Day 22)
- [ ] Progress tracker updated for Days 1–6
