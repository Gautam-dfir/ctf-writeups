# Week 2: Probability, Statistics, Calculus and Optimization

**Goal:** understand models as conditional-probability estimators that are *trained by gradient descent*, and see that attackers use the very same gradients on inputs instead of weights.

| Day | Lesson | Lab | Time |
|---|---|---|---|
| 7 | [Probability & Bayes: base-rate fallacy](Day-07-Probability-and-Bayes.md) | `d07_bayes_alerts.py` | 2h55 |
| 8 | [Statistics, softmax, cross-entropy](Day-08-Statistics-Distributions-Softmax.md) | `d08_stats_softmax.py` | 3h00 |
| 9 | [Derivatives & chain rule](Day-09-Derivatives-and-Chain-Rule.md) | `d09_derivatives.py` | 2h55 |
| 10 | [Gradients, and the gradient w.r.t. the input](Day-10-Partial-Derivatives-Gradients.md) | `d10_gradients.py` | 3h00+ |
| 11 | [Gradient descent & SGD](Day-11-Gradient-Descent.md) | `d11_gradient_descent.py` | 2h50 |
| 12 | [Review, quiz, challenge](Day-12-Week-2-Review.md) | `challenge_w2.py` | 2h30 |

**Skip test:** quiz ≥ 9/10 and `challenge_w2.py` passing within 60 min → compress to Days 7, 10, 11.

---

## Weekly quiz (pass ≥ 8/10)

1. A phishing detector has TPR 0.98 and FPR 0.005. 1 in 2,000 emails is phishing. What fraction of flagged emails are actually phishing?
2. State Bayes' theorem and label prior, likelihood and posterior.
3. Compute softmax([1, 1, 1]) and softmax([3, 0, 0]) (to 2 decimals).
4. A model gives the true class probability 0.5. What is the cross-entropy loss (natural log)?
5. Why subtract max(z) inside softmax?
6. Derivative of f(x) = (2x + 1)³ via the chain rule?
7. For p = σ(w · x + b), give ∇ₓp. What determines its sign?
8. Why is sign(∇ₓL) the best perturbation direction under an L∞ constraint?
9. Gradient descent on a direction with curvature 8: which learning rates diverge?
10. Give one way the *same optimizer* is used by a defender (training) and by an attacker.

<details><summary>Answers</summary>

1. P = 0.98·0.0005 / (0.98·0.0005 + 0.005·0.9995) = 0.00049/(0.00049 + 0.0049975) ≈ 0.089 (≈ 8.9%).
2. P(H|E) = P(E|H)P(H)/P(E): P(H) prior, P(E|H) likelihood, P(H|E) posterior, P(E) evidence.
3. [0.33, 0.33, 0.33]; e³ = 20.09, so [20.09, 1, 1]/22.09 = [0.91, 0.05, 0.05].
4. −ln 0.5 ≈ 0.693.
5. Prevents overflow in exp; softmax is invariant to subtracting a constant.
6. 3(2x+1)²·2 = 6(2x+1)².
7. p(1 − p)·w; sign is sign(w) because p(1 − p) > 0.
8. Each coordinate can move ±ε independently; the linear approximation of the loss change is Σ g_i δ_i, maximized by δ_i = ε·sign(g_i) (Hölder).
9. η ≥ 2/8 = 0.25 diverges (η = 0.25 oscillates without converging; above it, it grows).
10. Defender: SGD/Adam minimizing training loss over weights. Attacker: gradient ascent/PGD/Adam maximizing loss over input perturbations (or optimizing poison data).
</details>

---

## Weekly practical challenge

**File:** [`labs/challenge_w2.py`](labs/challenge_w2.py). Implement `bayes_posterior`, `softmax` (stable, with temperature), `numerical_grad`, `gradient_descent`, `evade_logistic`.

**Acceptance criteria**
- All five tests print **PASS**.
- `softmax` handles inputs around 10⁴ without overflow.
- `evade_logistic` keeps ‖x' − x‖∞ ≤ ε and pushes σ below 0.5 in the test case.

**Stretch:** extend `gradient_descent` with momentum and show it converges in fewer steps on the elongated bowl from Day 11.

Reference: `labs/solutions/challenge_w2_solution.py`.
