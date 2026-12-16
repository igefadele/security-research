# Continuous Cloud Compliance, AI Remediation & Governance Suite

This repository houses the public replication packages, empirical datasets, and simulation code for submission-ready papers in the **GRCCREST** research series.

> **Project Scope:** Systems Security, Compliance Automation & Regulatory Governance  
> **Lead Researcher:** Ige Amos Fadele (GRC Crest / Independent)  
> **ORCID:** [https://orcid.org/0009-0005-7288-5188](https://orcid.org/0009-0005-7288-5188)  

---

## Submission-Ready Papers in this Research Suite

| Paper / Topic Slug | Paper Title | Status | Replication Package | DOI / Zenodo |
|---|---|:---:|:---:|:---:|
| **`paper1-compliance-control-automation-taxonomy`** | *Compliance Control Automation Taxonomy — Which Compliance Controls Can Actually Be Automated? A Three-Tier Classification of SOC 2, ISO 27001, and NIST SP 800-53 for Continuous Cloud Governance* | Submission-Ready | [`./papers/paper1-compliance-control-automation-taxonomy`](./papers/paper1-compliance-control-automation-taxonomy) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper2-algorithmic-regulatory-convergence-ndpa-gdpr-soc2`** | *Algorithmic Regulatory Convergence — A Formal Semantic Ontology Harmonizing SOC 2, ISO 27001, NIST SP 800-53, GDPR, and the Nigeria Data Protection Act* | Submission-Ready | [`./papers/paper2-algorithmic-regulatory-convergence-ndpa-gdpr-soc2`](./papers/paper2-algorithmic-regulatory-convergence-ndpa-gdpr-soc2) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper3-autonomous-cloud-remediation-human-firewall-eu-ai-act`** | *Autonomous Cloud Remediation and the Human Firewall — Establishing Legal Liability, Deterministic Guardrails, and Oversight Baselines Under the EU AI Act* | Submission-Ready | [`./papers/paper3-autonomous-cloud-remediation-human-firewall-eu-ai-act`](./papers/paper3-autonomous-cloud-remediation-human-firewall-eu-ai-act) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper4-economics-of-continuous-compliance-activity-based-costing`** | *The Economics of Continuous Compliance — An Activity-Based Costing Model and Break-Even Analysis of Continuous Controls Monitoring (CCM) Platforms* | Submission-Ready | [`./papers/paper4-economics-of-continuous-compliance-activity-based-costing`](./papers/paper4-economics-of-continuous-compliance-activity-based-costing) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |

---

## Repository Architecture

This repository operates as a **modular research monorepo**. Each publication-ready paper is housed in a self-contained subfolder under `papers/` named after its specific topic:

```
grccrest/
├── .github/workflows/
│   └── zenodo-subfolder-publish.yml   # Scoped GitHub Action for automated per-paper Zenodo deposits
├── papers/
│   ├── paper1-compliance-control-automation-taxonomy/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper2-algorithmic-regulatory-convergence-ndpa-gdpr-soc2/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper3-autonomous-cloud-remediation-human-firewall-eu-ai-act/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper4-economics-of-continuous-compliance-activity-based-costing/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
├── .gitignore
├── CITATION.cff                       # Collective research suite citation
└── README.md                          # Executive dashboard and paper index
```

---

## Zenodo DOI & Archival Releases

Each paper subfolder is archived on Zenodo with a **permanent Zenodo Concept DOI** representing the work across its lifecycle, alongside versioned snapshot DOIs (`<slug>-v<version>`) corresponding to specific peer-reviewed revisions. Reviewers and readers can access the frozen archival snapshots and cite specific versions directly via the Zenodo badges in the table above or the `CITATION.cff` file inside each paper directory.

---

## Replication & Usage Instructions

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/igefadele/grccrest.git
   cd grccrest
   ```
2. **Navigate to the Target Paper Package:**
   ```bash
   cd papers/paper1-compliance-control-automation-taxonomy
   ```
3. **Execute Numerical Models & Reproduce Plots:**
   Inspect the paper-specific `README.md` for exact dependencies, then execute the replication scripts directly.

---

## Citation

```bibtex
@misc{fadele2026_grccrest_suite,
  title={Continuous Cloud Compliance, AI Remediation & Governance Suite},
  author={Ige Amos Fadele},
  year={2026},
  howpublished={\url{https://github.com/igefadele/grccrest}}
}
```

---
*Maintained under Open Science principles for rigorous academic verification and algorithmic reproducibility.*
