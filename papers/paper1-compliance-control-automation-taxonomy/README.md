# Compliance Control Automation Taxonomy

## Which Compliance Controls Can Actually Be Automated? A Three-Tier Classification of SOC 2, ISO 27001, and NIST SP 800-53 for Continuous Cloud Governance

**Author:** Ige Amos Fadele  
**Academic Series:** GRC Crest Technical Research Package  
**Focus Domain:** Cloud Security Governance, Systems Telemetry & Policy-as-Code  
**Target Repository:** Dedicated research package for submission, verification, and empirical reproduction.

---

## 1. Executive Summary & Research Insights

Commercial governance, risk, and compliance software vendors routinely advertise "100% automated compliance" for modern cloud environments. This assertion conflates deterministic infrastructure configuration checks with subjective organizational governance.

This paper establishes an empirical decomposition of 144 controls across the AICPA SOC 2 Type II Trust Services Criteria and ISO/IEC 27001:2022 Annex A:
1. **Tier 1 (Telemetry-Automatable):** 61 controls (42.4%) verifiable via deterministic cloud APIs (AWS SDK, OPA Rego).
2. **Tier 2 (Artifact-Synthesizable):** 42 controls (29.1%) evaluated via semi-structured document ingestion and language models with schema constraints.
3. **Tier 3 (Intrinsically Manual):** 41 controls (28.5%) requiring human judgment, ethical oversight, physical inspection, or board governance.

### Key Numerical Findings (Exact Invariants)
- **Deterministic API Coverage:** Evaluates at most **42.4%** of mandatory controls.
- **Probabilistic Document Synthesis:** Extends cumulative automatable coverage to **71.5%**.
- **Irreducible Human Oversight:** **28.5%** of controls strictly demands human deliberation.
- **Impossibility Theorem:** Formally proves that fully autonomous compliance without human review is uncomputable under modern regulatory frameworks.

---

## 2. Directory Contents & Artifact Inventory

| File Name | Format | Description |
| :--- | :---: | :--- |
| `paper1-compliance-control-automation-taxonomy.md` | Markdown | Full research manuscript formatted for archival peer-reviewed journal submission (28 unique peer-reviewed citations). |
| `paper1-compliance-control-automation-taxonomy.docx` | DOCX | Compiled Word document using official reference docx template with embedded 300 DPI figures and citations. |
| `data/soc2_iso27001_144_controls_taxonomy.csv` | CSV | Raw empirical control dataset cataloging all 144 controls across SOC 2 and ISO 27001 with tier classifications. |
| `data/control_taxonomy_summary_metrics.csv` | CSV | Aggregated empirical summary metrics for SOC 2, ISO 27001, and the Combined Portfolio. |
| `scripts/analyze_control_taxonomy.py` | Python 3 | Python script calculating taxonomy statistics and rendering 300 DPI publication figures. |
| `figures/figure_control_distribution.png` | PNG (300 DPI) | Publication-grade chart illustrating the 3-tier distribution across frameworks and combined donut breakdown. |
| `figures/figure_human_firewall_architecture.png` | PNG (300 DPI) | Vector-crisp diagram of the 5-layer Continuous Autonomous Governance Architecture and High-Judgment Human Firewall. |
| `scripts/compliance_control_taxonomy_analysis.ipynb` | Jupyter Notebook | Interactive replication notebook demonstrating dataset loading, cross-tabulations, and visualizations. |
| `scripts/generate_notebook.py` | Python 3 | Automated builder script creating the reproducible Jupyter notebook. |

---

## 3. Step-by-Step Reproduction Guide

### A. Environment Requirements
- Python 3.9+ with `numpy`, `pandas`, and `matplotlib`.
- Pandoc 3.0+ with citeproc for document compilation.

### B. Re-running the Taxonomy Analysis and Plotting
Execute the analysis script to regenerate summary metrics and figures:
```bash
python scripts/analyze_control_taxonomy.py
```

### C. Re-generating the Interactive Notebook
```bash
python scripts/generate_notebook.py
```

```bash
pandoc paper1-compliance-control-automation-taxonomy.md \
  --citeproc \
  -o paper1-compliance-control-automation-taxonomy.docx
```

---

## 4. Suggested Citation

```bibtex
@article{fadele2026compliance,
  title={Which Compliance Controls Can Actually Be Automated? A Three-Tier Classification of SOC 2, ISO 27001, and NIST SP 800-53 for Continuous Cloud Governance},
  author={Fadele, Ige Amos},
  journal={Computers & Security},
  year={2026},
  month={October}
}
```

---

[← Back to Research Suite Overview](../../README.md)
