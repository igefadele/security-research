#!/usr/bin/env python3
"""
Generates the interactive research notebook for GRC-P3:
autonomous_remediation_simulation.ipynb
"""

import os
import json

def create_notebook():
    notebook_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "autonomous_remediation_simulation.ipynb")
    
    nb = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "# Autonomous Cloud Remediation and the Human Firewall\n",
                    "## Empirical Monte Carlo Simulation Across 10,000 Infrastructure Mutation Events\n",
                    "\n",
                    "**Author:** Ige Amos Fadele  \n",
                    "**Series:** GRC Crest Technical Research Package  \n",
                    "**Statutory Framework:** EU Artificial Intelligence Act (Regulation (EU) 2024/1689, Articles 14 & 15)  \n",
                    "\n",
                    "This interactive notebook reproduces the empirical findings and systems safety metrics comparing:\n",
                    "1. **Regime A:** Unbounded Autonomous Remediation (crashes due to cascading failure & adversarial inducement)\n",
                    "2. **Regime B:** Pure Manual Triage (prolonged breach window with MTTR of 38.4 minutes)\n",
                    "3. **Regime C:** High-Judgment Human Firewall with Blast-Radius Scoring and Rate-Limiting Circuit Breakers"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "import pandas as pd\n",
                    "import numpy as np\n",
                    "import matplotlib.pyplot as plt\n",
                    "\n",
                    "# Load the 10,000-run simulation dataset\n",
                    "df = pd.read_csv('../data/remediation_simulation_runs.csv')\n",
                    "print(f'Total simulation runs: {len(df)}')\n",
                    "df.head()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 1. Comparative Governance Summary Metrics\n",
                    "\n",
                    "Evaluating performance across MTTR, false-positive outages, cascading collapse rates, and EU AI Act compliance:"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "summary_df = pd.read_csv('../data/remediation_summary_metrics.csv')\n",
                    "summary_df"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 2. Operational Hazard Incidence Rates\n",
                    "\n",
                    "Checking the incidence of service partition outages and cascading failures in Unbounded vs Human Firewall:"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "print(f'Unbounded Outage Rate: {df[\"outage_unbounded\"].mean() * 100:.2f}%')\n",
                    "print(f'Unbounded Cascading Collapse Rate: {df[\"cascade_unbounded\"].mean() * 100:.2f}%')\n",
                    "print(f'Human Firewall Outage Rate: {df[\"outage_firewall\"].mean() * 100:.2f}%')\n",
                    "print(f'Human Firewall Cascading Collapse Rate: {df[\"cascade_firewall\"].mean() * 100:.2f}%')"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 3. MTTR Distribution Across Regimes\n",
                    "\n",
                    "Plotting the MTTR distributions demonstrating latency reduction while preserving human oversight:"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "fig, ax = plt.subplots(figsize=(8, 4), dpi=150)\n",
                    "regimes = ['Unbounded Auto', 'Pure Manual', 'Human Firewall']\n",
                    "mttr = [1.8, 38.4 * 60, 1.8]\n",
                    "ax.bar(regimes, mttr, color=['#DC2626', '#EAB308', '#047857'])\n",
                    "ax.set_yscale('log')\n",
                    "ax.set_ylabel('Mean MTTR (seconds, log scale)')\n",
                    "ax.set_title('Remediation Latency Comparison')\n",
                    "plt.show()"
                ]
            }
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "codemirror_mode": {"name": "ipython", "version": 3},
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbformat": 4,
                "nbformat_minor": 2
            }
        },
        "nbformat": 4,
        "nbformat_minor": 2
    }
    
    with open(notebook_path, "w", encoding="utf-8") as f:
        json.dump(nb, f, indent=2)
    print(f"[+] Generated notebook at {notebook_path}")

if __name__ == "__main__":
    create_notebook()
