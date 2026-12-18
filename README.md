# Digital Systems' Security, Governance, and Compliance

This repository houses the public replication packages, empirical datasets, and simulation code for published and submitted papers in this research theme.

> **Theme Scope:** Policy-as-Code, Adversarial AI Safety, Regulatory Informatics, and Automated Threat Governance.

> **Lead Researcher:** Ige Amos Fadele  
> **ORCID:** [https://orcid.org/0009-0008-1730-2124](https://orcid.org/0009-0008-1730-2124)  

---

## Papers in this Research Suite

| Paper / Topic Slug | Paper Title | Replication Package | DOI / Zenodo |
|---|---|:---:|:---:|
| **`paper1-compliance-control-automation-taxonomy`** | *Which Compliance Controls Can Actually Be Automated? A Three-Tier Classification of SOC 2, ISO 27001, and NIST SP 800-53 for Continuous Cloud Governance* | [`./papers/paper1-compliance-control-automation-taxonomy`](./papers/paper1-compliance-control-automation-taxonomy) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper2-algorithmic-regulatory-convergence-ndpa-gdpr-soc2`** | *Algorithmic Regulatory Convergence: A Formal Semantic Ontology Harmonizing SOC 2, ISO 27001, NIST SP 800-53, GDPR, and the Nigeria Data Protection Act* | [`./papers/paper2-algorithmic-regulatory-convergence-ndpa-gdpr-soc2`](./papers/paper2-algorithmic-regulatory-convergence-ndpa-gdpr-soc2) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper3-autonomous-cloud-remediation-human-firewall-eu-ai-act`** | *Autonomous Cloud Remediation and the Human Firewall: Establishing Legal Liability, Deterministic Guardrails, and Oversight Baselines Under the EU AI Act* | [`./papers/paper3-autonomous-cloud-remediation-human-firewall-eu-ai-act`](./papers/paper3-autonomous-cloud-remediation-human-firewall-eu-ai-act) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper4-economics-of-continuous-compliance-activity-based-costing`** | *The Economics of Continuous Compliance: An Activity-Based Costing Model of Automated Cloud Telemetry versus Periodic Audit Sprints* | [`./papers/paper4-economics-of-continuous-compliance-activity-based-costing`](./papers/paper4-economics-of-continuous-compliance-activity-based-costing) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper5-synthetic-ad-fraud-benchmark`** | *A Synthetic Benchmark and Taxonomy for Affiliate Fraud Detection: Evaluating Classifiers Under the Zero-Ground-Truth Paradox* | [`./papers/paper5-synthetic-ad-fraud-benchmark`](./papers/paper5-synthetic-ad-fraud-benchmark) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper6-data-protection-affiliate-tracking-ndpa-gdpr`** | *Data Protection and Tracking in Affiliate Ad-Tech: Reconciling Cookie Deprecation, the Nigeria Data Protection Act (NDPA 2023), and the GDPR* | [`./papers/paper6-data-protection-affiliate-tracking-ndpa-gdpr`](./papers/paper6-data-protection-affiliate-tracking-ndpa-gdpr) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper7-threat-modeling-aml-payout-gateways`** | *Security Threat Modeling and AML/KYC Compliance for Automated Affiliate Payout Gateways* | [`./papers/paper7-threat-modeling-aml-payout-gateways`](./papers/paper7-threat-modeling-aml-payout-gateways) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper8-health-data-sovereignty-ndpa-gdpr`** | *Cross-Facility Telemetry and Patient Privacy in Federated Health Platforms: Evaluating the Nigeria Data Protection Act (NDPA 2023) Against GDPR and HIPAA* | [`./papers/paper8-health-data-sovereignty-ndpa-gdpr`](./papers/paper8-health-data-sovereignty-ndpa-gdpr) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |
| **`paper9-controlled-substances-pos-governance`** | *Point-of-Sale Verification and Controlled Substance Governance in Fragmented Retail Drug Markets: A Regulatory Informatics Architecture* | [`./papers/paper9-controlled-substances-pos-governance`](./papers/paper9-controlled-substances-pos-governance) | [![DOI](https://zenodo.org/badge/DOI/zenodo.pending.svg)](https://zenodo.org/) |

---

## Repository Architecture

This repository operates as a **modular research monorepo**. Each publication-ready paper is housed in a self-contained subfolder under `papers/` named after its specific topic:

```
security-research/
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
│   ├── paper5-synthetic-ad-fraud-benchmark/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper6-data-protection-affiliate-tracking-ndpa-gdpr/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper7-threat-modeling-aml-payout-gateways/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper8-health-data-sovereignty-ndpa-gdpr/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
│   ├── paper9-controlled-substances-pos-governance/
│   │   ├── README.md                  # Paper replication guide and artifact inventory
│   │   ├── CITATION.cff               # Granular Citation File Format (CFF 1.2.0)
│   │   ├── scripts/                   # Simulation scripts, notebooks, and code
│   │   ├── data/                      # Raw benchmarks and summary statistics (*.csv, *.json)
│   │   └── figures/                   # Publication-grade vector-crisp diagrams (*.png)
├── .gitignore
├── CITATION.cff                       # Collective research suite citation
└── README.md                          # Executive dashboard and paper index
```
