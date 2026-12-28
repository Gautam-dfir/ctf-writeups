# Month 1: AI & Machine Learning Fundamentals

**Practical objective:** build, train, evaluate and *attack* simple ML models from scratch.
**Gate G1:** [Month 1 exam](../Assessments/Month-01-Exam.md) + [Project 1](../Projects/Project-01-ML-From-Scratch/README.md) ≥ "Proficient".

| Week | Theme | Folder | Challenge |
|---|---|---|---|
| 1 | AI landscape, Python/NumPy/Pandas, vectors, norms, matrices | [Week-01](Week-01-AI-Landscape-Python-LinearAlgebra/) | `challenge_w1.py` (vectorized toolkit) |
| 2 | Probability, Bayes, softmax, derivatives, gradients, gradient descent | [Week-02](Week-02-Probability-Calculus-Optimization/) | `challenge_w2.py` (optimize + evade) |
| 3 | Splits & leakage, linear/logistic regression, trees, k-means | [Week-03](Week-03-Supervised-Unsupervised-Learning/) | `challenge_w3.py` (learners from scratch) |
| 4 | Overfitting, metrics, neurons, backprop, Project 1 | [Week-04](Week-04-Evaluation-Generalization-Neural-Networks/) | Project 1 |

## What makes this month security-specific
Every lesson ends in an attack or a security measurement on a model *you* built:

| Day | Security takeaway you will have demonstrated |
|---|---|
| 1 | 15% label flipping drops attack recall 0.546 → 0.417 |
| 4 | An L∞ budget of 0.01 shifts a 10,000-dim linear score by 80 when aligned, ~1 when random |
| 7 | A 99%-TPR / 1%-FPR detector has 0.98% precision at a 1-in-10,000 base rate |
| 10 | A gradient-sign step of ε = 0.2 flips P(malicious) 0.996 → 0.144 |
| 13 | A memorizing model scores 1.000 on a leaky split and 0.595 on new families |
| 14 | One poisoned point shifts a regression weight by 26% |
| 16 | 45% of detected attacks evade a tree by changing one feature |
| 17 | Mimicking a normal cluster drops anomaly precision 0.97 → 0.10 |
| 19 | Unpruned tree: train confidence 1.000 vs test 0.909 (membership signal) |
| 22 | FGSM through your own backprop: 0.963 → 0.560 accuracy at ε = 0.3 |
| P1 | Realistic URL rewrites evade 68.1% of detected phishing; a spurious feature alone evades 25.3% |

## Setup
`source .envs/m1/bin/activate` (see [Environment-Setup.md](../Environment-Setup.md)). All labs run in seconds on a CPU and write plots to each week's `labs/out/`.

## Skip test (fast track for the whole month)
Pass the [Month 1 exam](../Assessments/Month-01-Exam.md) Part A with ≥ 85% and complete Part B, task 2, within 60 minutes → do Week 3 Day 15, Week 4 Day 22 and Project 1 only (≈ 1 week).
