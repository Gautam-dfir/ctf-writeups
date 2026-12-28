# Week 4: Evaluation, Generalization and First Neural Networks

**Goal:** measure models honestly (generalization, security metrics, ASR), build a neural network from scratch, and deliver Project 1.

| Day | Lesson | Lab | Time |
|---|---|---|---|
| 19 | [Overfitting, regularization, CV (and membership leakage)](Day-19-Overfitting-Regularization-Cross-Validation.md) | `d19_overfitting.py` | 3h00 |
| 20 | [Metrics for security detection](Day-20-Evaluation-Metrics-for-Security.md) | `d20_metrics.py` | 2h50 |
| 21 | [The artificial neuron, XOR, hidden layers](Day-21-The-Artificial-Neuron.md) | `d21_perceptron.py` | 2h45 |
| 22 | [2-layer NN from scratch + backprop + FGSM](Day-22-Neural-Network-From-Scratch-Backprop.md) | `d22_mlp_numpy.py` | 3h30 |
| 23 | [Project 1 build day](Day-23-Project-1-Build-Day.md) | `Projects/Project-01-ML-From-Scratch` | 3h00 |
| 24 | [Month 1 exam + P1 delivery](Day-24-Month-1-Exam-and-Project-Delivery.md) | [Month-01-Exam](../../Assessments/Month-01-Exam.md) | 3h00 |

## Weekly quiz (pass ≥ 8/10; take on Day 23 morning)

1. Train MSE 0.02, validation MSE 0.40. Diagnose and give two fixes.
2. Write the ridge objective and say what λ controls.
3. Why does an unpruned tree leak training-set membership more than a depth-3 tree?
4. TP = 30, FP = 270, FN = 20. Compute precision and recall.
5. Why can ROC-AUC be 0.96 while PR-AUC is 0.40?
6. Define attack success rate correctly, with its two required qualifiers.
7. Write a neuron's computation and name three activation functions.
8. Prove in two lines that XOR isn't linearly separable (or sketch the geometric argument).
9. In backprop for p = σ(H W₂ + b₂), what is ∂L/∂s for BCE loss averaged over n?
10. What extra matrix multiplication gives ∂L/∂X in your Day 22 network, and who uses it?

<details><summary>Answers</summary>

1. Overfitting. Regularize (L2/depth limit), simplify, add data, early stopping.
2. (1/n)‖Xw − y‖² + λ‖w‖²; λ sets how strongly large weights are penalized (bias–variance trade-off).
3. It is ~100% confident on its own training records but less confident on unseen ones, and that gap is the membership signal.
4. Precision 30/300 = 0.10; recall 30/50 = 0.60.
5. ROC normalizes within classes and ignores the base rate; with very rare positives, a small FPR still produces many more FPs than TPs, which PR exposes.
6. Fraction of attack attempts achieving the attacker's goal, computed over samples the model originally handled correctly, at a stated attacker budget/threat model.
7. a = g(w · x + b); step, sigmoid, tanh, ReLU (GELU).
8. See Day 21 §8: the class-1 constraints imply w₁ + w₂ + b > 0, contradicting (1,1) being class 0.
9. (p − y)/n.
10. dX = dZ₁ @ W₁, the attacker's input gradient for FGSM/PGD.
</details>

## Weekly practical challenge
**Project 1** is this week's practical challenge. Acceptance criteria are in the [project rubric](../../Projects/Project-01-ML-From-Scratch/README.md#evaluation-criteria-score-100-proficient--70) (≥ 70/100).
