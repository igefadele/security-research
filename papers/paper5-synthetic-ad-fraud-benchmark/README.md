# A Synthetic Benchmark and Taxonomy for Affiliate Fraud Detection: Evaluating Classifiers Under the Zero-Ground-Truth Paradox

## A Synthetic Benchmark and Taxonomy for Affiliate Fraud Detection: Evaluating Classifiers Under the Zero-Ground-Truth Paradox

**Author:** Ige Amos Fadele  
**ORCID:** [https://orcid.org/0009-0005-7288-5188](https://orcid.org/0009-0005-7288-5188)  
**Academic Series:** SAVILIATE Research Portfolio (SAV-P1)  
**Focus Domain:** Applied Machine Learning, Cybersecurity & Ad-Tech Fraud  
**Target Repository:** Dedicated research package for submission, verification, and empirical reproduction.  

---

## 1. Executive Summary & Research Insights

In digital performance marketing, verifying the authenticity of customer acquisition signals is hindered by the **zero-ground-truth paradox**: production ad networks rarely possess verified negative labels, and commercial vendors keep proprietary clickstream logs confidential. Consequently, academic researchers and fraud engineering teams lack open, standardized testbeds to benchmark detection algorithms.

This paper establishes a parameterized synthetic benchmarking framework modeling a 50,000-interaction ad-traffic corpus across authentic shopping journeys and three canonical attack vectors:
1. **Cookie Stuffing / Phantom Redirections:** Sub-second background redirects designed to overwrite attribution cookies without consumer engagement.
2. **Bot-Driven Lead Form Injection:** Headless automated scripts submitting synthetic customer profiles under rigid, robotic latency distributions.
3. **Collusive Affiliate Sybil Rings:** Distributed networks of coordinated accounts cycling transactions to harvest introductory bounties, forming dense bipartite interaction clusters.

### Key Numerical Findings (Exact Invariants)
- **Supervised Detection Baseline:**
  - **Random Forest:** Accuracy: **1.0000**, Recall (All Fraud): **1.0000**, ROC-AUC: **1.0000**.
  - **Gradient Boosting:** Accuracy: **1.0000**, Recall (All Fraud): **1.0000**, ROC-AUC: **1.0000**.
  - **Logistic Regression:** Accuracy: **0.9999**, Precision: **0.9996**, Recall: **1.0000**, ROC-AUC: **1.0000**.
- **Unsupervised Anomaly Blind Spots (Isolation Forest):**
  - Aggregate Accuracy: **0.9448**, Precision: **0.8652**, Recall: **0.8576**, ROC-AUC: **0.9852**.
  - High recall on topological graph anomalies (**Sybil Rings: 99.39%**) and robotic forms (**Bot Leads: 95.78%**).
  - Severe vulnerability on high-velocity redirects (**Cookie Stuffing: 67.53% recall**), proving that unsupervised isolation cannot replace supervised models.
- **Adversarial Perturbation Resilience:**
  - Under severe continuous behavioral feature jitter ($\sigma = 0.5$), Gradient Boosting retains **99.96% recall** (ROC-AUC: **0.9999**).
  - Random Forest recall gracefully degrades from **1.0000** to **0.9756**, preserved by orthogonal device entropy and graph clustering features.
- **Economic Deterrence Link (The Becker Boundary):**
  - Under Gradient Boosting ($d = 0.9996$), required escrow collateral is negligible ($\lambda \ge 0.0004 \cdot w$).
  - Under unsupervised detection of cookie stuffing ($d = 0.6753$), required collateral explodes to $\lambda \ge 0.481 \cdot w$, requiring platforms to lock 50% of promoter earnings to maintain deterrence.

---

## 2. Directory Contents & Artifact Inventory

| File Name | Format | Description |
| :--- | :---: | :--- |
| `Preprint / Manuscript PDF` | PDF | Available via Zenodo / arXiv DOI archive (see root [README](../../README.md)). |
| `scripts/simulate_ad_fraud_benchmark.py` | Python 3 | Calibrated data generator and ML evaluation pipeline producing the 50,000-interaction dataset, metrics, and figures. |
| `data/ad_fraud_synthetic_dataset.csv` | CSV | Raw row-level synthetic dataset containing 50,000 rows across 7 behavioral and graph telemetry features. |
| `data/ad_fraud_benchmark_metrics.csv` | CSV | Summary evaluation table reporting Accuracy, Precision, Recall, F1, ROC-AUC, and attack-specific recall. |
| `data/ad_fraud_sensitivity_analysis.csv` | CSV | Empirical records of classifier recall degradation under adversarial feature jitter ($\sigma \in [0.0, 0.5]$). |
| `figures/fraud_benchmark_performance.png` | PNG (300 DPI) | 4-panel publication-grade figure: ROC curves, attack-specific recall bars, evasion curves, and Gini importance. |
| `figures/figure_fraud_attack_taxonomy.png` | PNG (300 DPI) | Publication-grade architecture diagram showing attack vectors, feature extraction, and risk disposition. |
| `scripts/ad_fraud_benchmark_evaluation.ipynb` | Jupyter Notebook | Interactive computational notebook reproducing data loading, model evaluations, and plots. |
| `scripts/generate_notebook.py` | Python 3 | Automated builder script generating the reproducible Jupyter notebook. |

---

## 3. Mathematical & Algorithmic Formulation

Each interaction event is characterized by the feature vector:

$$\mathbf{x}_i = \left[ t_{\text{dwell}}, \; t_{\text{c2c}}, \; v_{\text{touch}}, \; H_{\text{device}}, \; D_{\text{IP}}, \; U_{\text{disp}}, \; C_{\text{bip}} \right] \in \mathbb{R}^7$$

The economic deterrence condition linking classifier recall ($d$) and escrow withholding ($\lambda$) to commission rate ($w$) is derived as:

$$\mathbb{E}[\pi_f] = (1 - d) w - d \lambda \le 0 \implies \lambda \ge \frac{w (1 - d)}{d}$$

---

## 4. Step-by-Step Reproduction Guide

### A. Environment Requirements
- Python 3.9+ with `numpy`, `pandas`, `scipy`, `scikit-learn`, `matplotlib`, and `nbformat`.

### B. Re-running the Benchmark Simulation
Execute the simulation script to regenerate the synthetic dataset, evaluation metrics, and figures:
```bash
python3 scripts/simulate_ad_fraud_benchmark.py
```

### C. Re-generating the Interactive Notebook
```bash
python3 scripts/generate_notebook.py
```

---

## 5. Suggested Citation

```bibtex
@article{fadele2026synthetic,
  title={A Synthetic Benchmark and Taxonomy for Affiliate Fraud Detection: Evaluating Classifiers Under the Zero-Ground-Truth Paradox},
  author={Fadele, Ige Amos},
  journal={Saviliate Research Portfolio},
  volume={Working Paper SAV-P1},
  pages={1--24},
  year={2026}
}
```

---

[← Back to Research Suite Overview](../../README.md)
