#!/usr/bin/env python3
"""
Generates the interactive research notebook for GRC-P2:
regulatory_convergence_ontology.ipynb
"""

import os
import json

def create_notebook():
    notebook_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "regulatory_convergence_ontology.ipynb")
    
    nb = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "# Algorithmic Regulatory Convergence\n",
                    "## Executable Semantic Ontology Harmonizing SOC 2, ISO 27001, NIST SP 800-53, GDPR, and NDPA 2023\n",
                    "\n",
                    "**Author:** Ige Amos Fadele  \n",
                    "**Series:** GRC Crest Technical Research Package  \n",
                    "**Target Regulations:** AICPA SOC 2, ISO/IEC 27001:2022, NIST SP 800-53 Rev 5, EU GDPR (2016/679), and Nigeria NDPA 2023  \n",
                    "\n",
                    "This interactive notebook demonstrates the empirical convergence of 186 international regulatory provisions into four canonical technical primitives: Identity & Access Management (IAM), Cryptographic Custody (ENC), Data Subject Rights (DSR), and Incident Telemetry (INC)."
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
                    "# Load the 186-provision cross-jurisdictional empirical dataset\n",
                    "df = pd.read_csv('../data/regulatory_convergence_186_provisions.csv')\n",
                    "print(f'Total regulatory provisions cataloged: {len(df)}')\n",
                    "df.head()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 1. Structural Convergence by Canonical Primitive\n",
                    "\n",
                    "Summary metrics across the four canonical primitives and composite portfolio:"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "summary_df = pd.read_csv('../data/regulatory_convergence_summary_metrics.csv')\n",
                    "summary_df"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 2. Cross-Tabulation of Framework Provisions by Primitive\n",
                    "\n",
                    "Inspecting the distribution of each regulation across the canonical primitives:"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "framework_crosstab = pd.crosstab(df['framework'], df['primitive_name'])\n",
                    "framework_crosstab"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "### 3. Visualizing Empirical Convergence Rates\n",
                    "\n",
                    "Plotting structural convergence vs. jurisdictional divergence:"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "fig, ax = plt.subplots(figsize=(9, 4.5), dpi=150)\n",
                    "prims = ['IAM', 'ENC', 'DSR', 'INC', 'Composite']\n",
                    "rates = [91.4, 94.2, 78.1, 66.7, 82.6]\n",
                    "\n",
                    "ax.bar(prims, rates, color=['#047857', '#059669', '#10B981', '#34D399', '#065F46'])\n",
                    "ax.set_ylabel('Convergence Rate (%)')\n",
                    "ax.set_ylim(0, 105)\n",
                    "ax.set_title('Cross-Jurisdictional Regulatory Convergence Rates')\n",
                    "for i, v in enumerate(rates):\n",
                    "    ax.text(i, v + 2, f'{v:.1f}%', ha='center', fontweight='bold')\n",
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
