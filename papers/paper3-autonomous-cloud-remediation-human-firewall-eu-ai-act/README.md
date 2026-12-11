# Autonomous Cloud Remediation and the Human Firewall

## Establishing Legal Liability, Deterministic Guardrails, and Oversight Baselines Under the EU AI Act

**Author:** Ige Amos Fadele  
**Academic Series:** GRC Crest Technical Research Package  
**Focus Domain:** Systems Safety, Autonomous Remediation & Algorithmic Liability  
**Target Repository:** Dedicated research package for submission, verification, and empirical reproduction.

---

## 1. Executive Summary & Research Insights

Continuous Controls Monitoring (CCM) platforms increasingly deploy automated remediation mechanisms to revoke compromised credentials, sever non-compliant network routes, or revert unauthorized infrastructure mutations. While automated rollbacks eliminate human latency during critical cyber incidents, they introduce severe operational and legal hazards: automated rollbacks can inadvertently terminate hospital telemetry, partition financial clearing pipelines, or trigger catastrophic cascading outages without human authorization.

Under Articles 14 and 15 of Regulation (EU) 2024/1689 (EU AI Act), this paper formalizes the High-Judgment Human Firewall:
1. **Blast-Radius Scoring:** Evaluates $\mathcal{I}(r) = w_1\text{Crit} + w_2\text{Conn} + w_3\text{Egress}$. Low-blast mutations ($\mathcal{I}(r) < \theta_{\text{safe}}$) heal autonomously in 1.8 seconds.
2. **Rate-Limiting Circuit Breakers:** Limits automated remediation to $K=5$ actions per 60-second sliding window, preventing runaway cascading outages.
3. **High-Judgment Human Gateway:** Isolates human cognitive intervention to three non-delegable escalation triggers: (1) Risk Acceptance Variances, (2) Unresolvable Incident Adjudication, and (3) Institutional Policy Governance.
4. **Cryptographic Decision Ledger:** Emits SHA-256 Merkle tree receipts providing non-repudiable evidentiary audit trails under EU AI Act post-market surveillance doctrines.

### Key Numerical Findings (Exact Invariants)
- **Mean MTTR:** **1.8 seconds** for 72.6% of automated events vs. **38.4 minutes** under manual triage.
- **False-Positive Outage Rate:** Dropped from **14.2%** under unbounded automation to **0.0%** under the Human Firewall.
- **Cascading Severance Rate:** Dropped from **8.4%** under unbounded automation to **0.0%**.
- **Adversarial Inducement Resilience:** Attacker exploit success dropped from **100.0%** down to **1.2%**.
- **Audit Completeness:** **100.0%** tamper-evident logging via Merkle tree receipts.

---

## 2. Directory Contents & Artifact Inventory

| File Name | Format | Description |
| :--- | :---: | :--- |
| `paper3-autonomous-cloud-remediation-human-firewall-eu-ai-act.md` | Markdown | Full research manuscript formatted for archival peer-reviewed journal submission (29 unique peer-reviewed citations). |
| `paper3-autonomous-cloud-remediation-human-firewall-eu-ai-act.docx` | DOCX | Compiled Word document using official reference docx template with embedded 300 DPI figures and citations. |
| `data/remediation_simulation_runs.csv` | CSV | Raw Monte Carlo event log containing 10,000 simulated infrastructure mutations across 250 microservices. |
| `data/remediation_summary_metrics.csv` | CSV | Aggregated empirical performance metrics across Unbounded, Manual, and Human Firewall regimes. |
| `scripts/simulate_remediation_guardrails.py` | Python 3 | Python script executing the 10,000-event Monte Carlo simulation and rendering 300 DPI publication figures. |
| `figures/figure_remediation_hazard_taxonomy.png` | PNG (300 DPI) | Publication-grade diagram of the three primary autonomous remediation hazard classes. |
| `figures/figure_human_firewall_topology.png` | PNG (300 DPI) | Vector-crisp flowchart of the High-Judgment Human Firewall and circuit breaker dispatch. |
| `figures/figure_simulation_remediation_performance.png` | PNG (300 DPI) | 4-panel empirical simulation plot (MTTR, failure rates, threshold sensitivity, and audit trail completeness). |
| `scripts/autonomous_remediation_simulation.ipynb` | Jupyter Notebook | Interactive replication notebook demonstrating simulation analysis and distributions. |
| `scripts/generate_notebook.py` | Python 3 | Automated builder script creating the reproducible Jupyter notebook. |

---

## 3. Step-by-Step Reproduction Guide

### A. Environment Requirements
- Python 3.9+ with `numpy`, `pandas`, and `matplotlib`.
- Pandoc 3.0+ with citeproc for document compilation.

### B. Re-running the Remediation Simulation
Execute the simulation script to regenerate the 10,000 runs and publication figures:
```bash
python scripts/simulate_remediation_guardrails.py
```

### C. Re-generating the Interactive Notebook
```bash
python scripts/generate_notebook.py
```

```bash
pandoc paper3-autonomous-cloud-remediation-human-firewall-eu-ai-act.md \
  --citeproc \
  -o paper3-autonomous-cloud-remediation-human-firewall-eu-ai-act.docx
```

---

## 4. Suggested Citation

```bibtex
@article{fadele2026autonomous,
  title={Autonomous Cloud Remediation and the Human Firewall: Establishing Legal Liability, Deterministic Guardrails, and Oversight Baselines Under the EU AI Act},
  author={Fadele, Ige Amos},
  journal={Harvard Journal of Law & Technology},
  year={2026},
  month={October}
}
```

---

[← Back to Research Suite Overview](../../README.md)
