# Week 3: Supervised and Unsupervised Learning

**Goal:** implement the classic learners from scratch, evaluate them honestly, and attack each one through its specific weakness (influence for regression, margin for logistic regression, thresholds for trees, blending for clustering).

| Day | Lesson | Lab | Time |
|---|---|---|---|
| 13 | [Problem framing, splits, data leakage](Day-13-Problem-Framing-Splits-Data-Leakage.md) | `d13_data_leakage.py` | 2h50 |
| 14 | [Linear regression from scratch](Day-14-Linear-Regression-From-Scratch.md) | `d14_linear_regression.py` | 3h00 |
| 15 | [Logistic regression from scratch](Day-15-Logistic-Regression-From-Scratch.md) | `d15_logistic_regression.py` | 3h20 |
| 16 | [Decision trees & ensembles](Day-16-Decision-Trees-and-Ensembles.md) | `d16_decision_trees.py` | 2h45 |
| 17 | [k-means & anomaly detection](Day-17-Unsupervised-Learning-KMeans-Anomaly-Detection.md) | `d17_kmeans_anomaly.py` | 2h50 |
| 18 | [Review, quiz, challenge](Day-18-Week-3-Review.md) | `challenge_w3.py` | 2h45 |

**Skip test:** quiz ≥ 9/10 and challenge passing within 75 min → compress to Days 13, 15, 18.

---

## Weekly quiz (pass ≥ 8/10)

1. Why does a random train/test split overestimate a malware classifier's performance on *new* malware families?
2. Name four types of data leakage.
3. Write the normal equation for linear regression.
4. Why is MSE particularly sensitive to poisoned/outlier points?
5. Write logistic regression's gradient ∂L/∂w for BCE loss.
6. For a logistic model with logit s and weights w, what is the minimal L∞ perturbation that flips the prediction?
7. Compute the Gini impurity of a node with 3 positives and 9 negatives.
8. Why does "no gradients" not make a decision tree robust?
9. List the two alternating steps of k-means, and why inertia never increases.
10. Explain, with an example, why an anomaly detector may miss a careful attacker.

<details><summary>Answers</summary>

1. Near-duplicate siblings of test samples appear in training, so the model is rewarded for memorization rather than generalization to unseen families.
2. Duplicate/near-duplicate, group, temporal, pre-processing (also label leakage).
3. AᵀAθ = Aᵀy (A = X with a ones column) → θ = (AᵀA)⁻¹Aᵀy.
4. Loss grows quadratically and gradient linearly with the residual, so extreme points dominate the fit.
5. (1/n)Xᵀ(p − y).
6. |s|/‖w‖₁ (applied as δ = −sign(s)·ε·sign(w)).
7. p = 0.25 → 1 − (0.0625 + 0.5625) = 0.375.
8. Attackers can use search/exact methods that cross thresholds; absent gradients only stop gradient-based attacks (cf. gradient masking).
9. Assign to nearest centroid; update centroids to means. Each step minimizes the objective with respect to one set of variables while the other is fixed.
10. E.g., exfiltration that matches a nightly backup's timing and volume falls inside a normal cluster, so its anomaly score is low.
</details>

---

## Weekly practical challenge

**File:** [`labs/challenge_w3.py`](labs/challenge_w3.py). Implement `gini`, `group_split`, `LogisticRegressionScratch`, `kmeans` (best of n_init), `precision_at_k`.

**Acceptance criteria**
- All five tests **PASS** (logistic regression within 1 percentage point of scikit-learn's accuracy; k-means inertia within 5% of scikit-learn's).
- NumPy only inside your implementations.

**Stretch:** add `class_weight="balanced"` support to your logistic regression (weight each example by n/(2·n_class)). You'll need it for Project 1's imbalanced data.

Reference: `labs/solutions/challenge_w3_solution.py`.
