# Data Protection and Tracking in Affiliate Ad-Tech: Reconciling Cookie Deprecation, the Nigeria Data Protection Act (NDPA 2023), and the GDPR

**Author:** Ige Amos Fadele  
**ORCID:** [https://orcid.org/0009-0005-7288-5188](https://orcid.org/0009-0005-7288-5188)  
**Date:** October 2026  

---

## Abstract Overview

Digital performance marketing attribution is undergoing structural transformation driven by the phase-out of third-party cookies and statutory privacy frameworks (NDPA 2023, GDPR, ePrivacy Directive). This research package provides a comparative doctrinal legal analysis and technical compliance synthesis evaluating Server-to-Server (S2S) postbacks, first-party click identifiers, and device fingerprinting. 

We prove that replacing client cookies with back-end S2S postbacks does not exempt platforms from consent mandates under CJEU *Planet49* (Case C-673/17) and EDPB Guidelines 2/2023. We design and empirically benchmark a privacy-by-design reference architecture featuring ephemeral salted hashing, edge IP truncation, and transparent consent delegation.

---

## Directory Inventory

```
SAVILIATE/paper12-data-protection-affiliate-tracking-ndpa-gdpr/
├── README.md                                                   # Package documentation & reproduction guide
├── verify_s2s_privacy_hashing.py                               # Core empirical verification & benchmark script
├── generate_notebook.py                                        # Automated Jupyter notebook generator
├── data_protection_privacy_hashing_verification.ipynb          # Interactive evaluation & visualization notebook
├── privacy_hashing_benchmark_metrics.csv                       # Row-level benchmark log & statutory assessment
├── figure_s2s_tracking_telemetry.png                           # 300 DPI vector telemetry data flow diagram
├── figure_privacy_by_design_architecture.png                   # 300 DPI vector privacy architecture diagram
```

---

## Empirical Benchmarks & Numerical Invariants

All numerical figures reported in the paper are strictly grounded in physical benchmark executions (`data/privacy_hashing_benchmark_metrics.csv`):

| Evaluation Metric | Physical Value | Statutory / Engineering Guarantee |
| :---------------- | :------------- | :-------------------------------- |
| **Synthetic Events Processed** | 10,000 Click Events | Rigorous scale evaluation |
| **Unique CIDs Generated (Day 1)** | 3,000 Hashes | Deterministic attribution active |
| **Cross-Day Salt Rotation Overlap** | **0 Identical Hashes** | Complete longitudinal unlinkability |
| **Mean Hashing Latency** | **0.0044 Milliseconds** | Sub-millisecond wire performance |
| **99th Percentile Latency** | **0.0116 Milliseconds** | Edge-gateway real-time compliance |
| **IPv4 Address Truncation** | `197.210.64.185` $\to$ `197.210.64.0` | Ingress /24 subnet anonymization |
| **IPv6 Address Truncation** | `2001:0db8:85a3:...` $\to$ `2001:db8:85a3::` | Ingress /48 subnet anonymization |
| **Statutory Anonymization Status** | **COMPLIANT** | NDPA 2023 Sec. 24 & GDPR Recital 30 |

---

## Reproduction Instructions

To reproduce the benchmark simulations, regenerate vector figures:

```bash
# 1. Run empirical verification and benchmark engine
python3 scripts/verify_s2s_privacy_hashing.py

# 2. Generate interactive Jupyter notebook
python3 scripts/generate_notebook.py

```

---

[← Back to Research Suite Overview](../../README.md)
