# Security Threat Modeling and AML/KYC Compliance for Automated Affiliate Payout Gateways

**Author:** Ige Amos Fadele  
**ORCID:** [https://orcid.org/0009-0005-7288-5188](https://orcid.org/0009-0005-7288-5188)  
**Date:** October 2026  

---

## Abstract Overview

Automated affiliate payout gateways operate at the intersection of high-frequency micro-disbursements, unvetted external promoters, and strict international Anti-Money Laundering and Counter-Terrorist Financing (AML/CFT) regulatory regimes. The automation of commission disbursements introduces severe cyber-security attack surfaces and financial crime vulnerabilities. Adversaries exploit platform trust through account takeovers, sybil referral rings, webhook replay attacks, and synthetic refund cycling to extract capital and launder illicit funds.

This research package presents an end-to-end security threat model and regulatory compliance architecture for automated performance marketing payout systems. Utilizing STRIDE and PASTA methodologies, we map adversary attack surfaces across tracking ingestion, commission reconciliation, and payment gateway disbursement tiers. We design and empirically verify a resilient reference architecture incorporating immutable double-entry ledger accounting, cryptographically signed idempotent webhooks, graph-based sybil ring detection, and automated tiered Know-Your-Customer (KYC) verification.

---

## Directory Inventory

```
SAVILIATE/paper13-threat-modeling-aml-payout-gateways/
├── README.md                                                 # Package documentation & reproduction guide
├── verify_payout_ledger_hmac.py                              # Core empirical verification & benchmark script
├── generate_notebook.py                                      # Automated Jupyter notebook generator
├── payout_security_threat_model_verification.ipynb           # Interactive evaluation & visualization notebook
├── payout_security_ledger_metrics.csv                        # Row-level benchmark log & statutory assessment
├── figure_payout_gateway_architecture.png                    # 300 DPI vector 4-tier system architecture diagram
├── figure_stride_attack_tree.png                             # 300 DPI vector STRIDE threat taxonomy diagram
├── figure_double_entry_ledger_state_machine.png              # 300 DPI vector ledger & escrow state machine
```

---

## Empirical Benchmarks & Numerical Invariants

All numerical figures reported in the paper are strictly grounded in physical benchmark executions (`data/payout_security_ledger_metrics.csv`):

| Evaluation Metric | Physical Value | Security / Audit Invariant |
| :---------------- | :------------- | :------------------------- |
| **Synthetic Webhook Requests** | 10,000 Requests | High-throughput stress test |
| **HMAC-SHA256 Mean Verification Latency** | **0.0085 Milliseconds** | Sub-millisecond wire execution |
| **HMAC-SHA256 99th Percentile Latency** | **0.0220 Milliseconds** | Edge-gateway real-time compliance |
| **Tampered Payload Rejection Rate** | **100.00%** | Absolute cryptographic integrity |
| **Replay Window Attack Detection** | **100.00%** | Expired timestamps rejected ($>300$s) |
| **Duplicate Webhook Filtering** | **6,540 Rejections** | Exact zero double-credit count |
| **Double-Entry Journal Entries** | 20,000 Ledger Rows | Multi-stage journal accounting |
| **Total Debits Processed** | **\$1,098,598.26** | Large-scale financial simulation |
| **Total Credits Processed** | **\$1,098,598.26** | Exact balance preservation |
| **Axiomatic Ledger Discrepancy** | **\$0.00000000** | Fundamental mathematical balance ($\Delta \equiv 0$) |
| **Sybil Ring Detection Precision** | **94.23%** | High-confidence fraud isolation |
| **Sybil Ring Detection Recall** | **49.00%** | Dense subnet anomaly detection |
| **Sybil Ring F1-Score** | **64.47%** | Balanced classification baseline |
| **Regulatory AML/CFT Compliance Status** | **COMPLIANT** | FATF Rec. 16 & CBN AML Regulations 2022 |

---

## Reproduction Instructions

To reproduce the benchmark simulations, regenerate vector figures:

```bash
# 1. Run empirical verification and benchmark engine
python3 scripts/verify_payout_ledger_hmac.py

# 2. Generate interactive Jupyter notebook
python3 scripts/generate_notebook.py

```

---

[← Back to Research Suite Overview](../../README.md)
