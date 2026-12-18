#!/usr/bin/env python3
"""
Synthetic Ad-Fraud Benchmark and Classifier Evaluation (SAVILIATE Paper 1)
Generates parameterized synthetic ad-traffic interactions across four classes:
1. Legitimate conversions
2. Cookie stuffing / phantom attribution
3. Bot-driven lead injection
4. Collusive affiliate Sybil rings

Benchmarks baseline classifiers (Logistic Regression, Random Forest, Gradient Boosting, Isolation Forest),
evaluates adversarial evasion degradation, and exports publication-grade 300 DPI figures and CSV logs.

Author: Ige Fadele
Academic Series: Saviliate Research Portfolio (SAV-P1)
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, IsolationForest
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, roc_curve, precision_recall_curve

def run_simulation():
    np.random.seed(42)
    output_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(output_dir, exist_ok=True)
    
    print("[*] Initializing synthetic ad-fraud benchmark simulation (50,000 interactions)...")
    
    TOTAL_SAMPLES = 50000
    N_LEGITIMATE = 40000    # 80%
    N_COOKIE_STUFF = 4000   # 8%
    N_BOT_LEAD = 3500       # 7%
    N_SYBIL_RING = 2500     # 5%
    
    records = []
    
    # -------------------------------------------------------------
    # 1. GENERATE SYNTHETIC CLASSES
    # -------------------------------------------------------------
    print("[*] Generating synthetic traffic profiles...")
    
    # Class 0: Legitimate User Conversions
    for i in range(N_LEGITIMATE):
        dwell_time = float(np.random.lognormal(mean=3.8, sigma=0.6)) # ~45s median
        c2c_sec = float(np.random.lognormal(mean=5.2, sigma=0.5))    # ~180s median
        touchpoint_velocity = float(np.random.gamma(shape=2.0, scale=1.5)) # low velocity
        device_entropy = float(np.clip(np.random.normal(0.85, 0.08), 0.5, 1.0))
        subnet_density = float(np.clip(np.random.beta(1.5, 8.0), 0.01, 0.4))
        user_agent_dispersion = float(np.clip(np.random.normal(0.78, 0.1), 0.4, 1.0))
        bipartite_clustering = float(np.clip(np.random.beta(1.2, 9.0), 0.01, 0.35))
        
        records.append({
            "interaction_id": f"int_{i+1:06d}",
            "attack_class": 0,
            "attack_type": "Legitimate",
            "dwell_time_sec": round(dwell_time, 2),
            "click_to_conversion_sec": round(c2c_sec, 2),
            "touchpoint_velocity": round(touchpoint_velocity, 2),
            "device_entropy": round(device_entropy, 4),
            "subnet_ip_density": round(subnet_density, 4),
            "user_agent_dispersion": round(user_agent_dispersion, 4),
            "bipartite_clustering_coef": round(bipartite_clustering, 4),
            "is_fraud": 0
        })
        
    # Class 1: Cookie Stuffing / Phantom Referral Drops
    for i in range(N_COOKIE_STUFF):
        dwell_time = float(np.random.exponential(scale=0.4) + 0.05) # sub-second redirects (<1s)
        c2c_sec = float(np.random.exponential(scale=2.5) + 0.1)      # near instantaneous
        touchpoint_velocity = float(np.random.gamma(shape=8.0, scale=3.0)) # intense burst
        device_entropy = float(np.clip(np.random.normal(0.35, 0.12), 0.05, 0.65))
        subnet_density = float(np.clip(np.random.beta(3.0, 5.0), 0.15, 0.7))
        user_agent_dispersion = float(np.clip(np.random.normal(0.40, 0.15), 0.1, 0.7))
        bipartite_clustering = float(np.clip(np.random.beta(2.0, 6.0), 0.05, 0.5))
        
        records.append({
            "interaction_id": f"int_{N_LEGITIMATE + i + 1:06d}",
            "attack_class": 1,
            "attack_type": "Cookie Stuffing",
            "dwell_time_sec": round(dwell_time, 2),
            "click_to_conversion_sec": round(c2c_sec, 2),
            "touchpoint_velocity": round(touchpoint_velocity, 2),
            "device_entropy": round(device_entropy, 4),
            "subnet_ip_density": round(subnet_density, 4),
            "user_agent_dispersion": round(user_agent_dispersion, 4),
            "bipartite_clustering_coef": round(bipartite_clustering, 4),
            "is_fraud": 1
        })
        
    # Class 2: Bot-Driven Fake Lead Form Injection
    for i in range(N_BOT_LEAD):
        dwell_time = float(np.random.normal(loc=3.2, scale=0.18)) # robotic fixed pacing (~3.2s)
        c2c_sec = float(np.random.normal(loc=12.0, scale=1.1))     # fixed robotic cadence
        touchpoint_velocity = float(np.random.gamma(shape=5.0, scale=2.0))
        device_entropy = float(np.clip(np.random.normal(0.22, 0.08), 0.02, 0.45))
        subnet_density = float(np.clip(np.random.beta(7.0, 2.0), 0.55, 0.98)) # datacenter clusters
        user_agent_dispersion = float(np.clip(np.random.normal(0.18, 0.06), 0.02, 0.38))
        bipartite_clustering = float(np.clip(np.random.beta(3.0, 4.0), 0.15, 0.65))
        
        records.append({
            "interaction_id": f"int_{N_LEGITIMATE + N_COOKIE_STUFF + i + 1:06d}",
            "attack_class": 2,
            "attack_type": "Bot Lead Injection",
            "dwell_time_sec": round(dwell_time, 2),
            "click_to_conversion_sec": round(c2c_sec, 2),
            "touchpoint_velocity": round(touchpoint_velocity, 2),
            "device_entropy": round(device_entropy, 4),
            "subnet_ip_density": round(subnet_density, 4),
            "user_agent_dispersion": round(user_agent_dispersion, 4),
            "bipartite_clustering_coef": round(bipartite_clustering, 4),
            "is_fraud": 1
        })
        
    # Class 3: Collusive Affiliate Sybil Rings
    for i in range(N_SYBIL_RING):
        dwell_time = float(np.random.lognormal(mean=3.2, sigma=0.4)) # mimics human timing (~25s)
        c2c_sec = float(np.random.lognormal(mean=4.5, sigma=0.4))    # reasonable funnel (~90s)
        touchpoint_velocity = float(np.random.gamma(shape=3.5, scale=1.8))
        device_entropy = float(np.clip(np.random.normal(0.68, 0.12), 0.35, 0.92))
        subnet_density = float(np.clip(np.random.beta(6.0, 3.0), 0.40, 0.92)) # shared proxy IPs
        user_agent_dispersion = float(np.clip(np.random.normal(0.62, 0.12), 0.25, 0.85))
        bipartite_clustering = float(np.clip(np.random.beta(8.0, 1.8), 0.70, 0.99)) # dense ring graph
        
        records.append({
            "interaction_id": f"int_{N_LEGITIMATE + N_COOKIE_STUFF + N_BOT_LEAD + i + 1:06d}",
            "attack_class": 3,
            "attack_type": "Collusive Sybil Ring",
            "dwell_time_sec": round(dwell_time, 2),
            "click_to_conversion_sec": round(c2c_sec, 2),
            "touchpoint_velocity": round(touchpoint_velocity, 2),
            "device_entropy": round(device_entropy, 4),
            "subnet_ip_density": round(subnet_density, 4),
            "user_agent_dispersion": round(user_agent_dispersion, 4),
            "bipartite_clustering_coef": round(bipartite_clustering, 4),
            "is_fraud": 1
        })
        
    df = pd.DataFrame(records)
    dataset_path = os.path.join(os.path.dirname(output_dir), "data", "ad_fraud_synthetic_dataset.csv")
    df.to_csv(dataset_path, index=False)
    print(f"[+] Exported synthetic dataset with {len(df)} rows to {dataset_path}")
    
    # -------------------------------------------------------------
    # 2. MACHINE LEARNING BENCHMARKING
    # -------------------------------------------------------------
    print("[*] Training and evaluating baseline machine learning detectors...")
    
    feature_cols = [
        "dwell_time_sec", "click_to_conversion_sec", "touchpoint_velocity",
        "device_entropy", "subnet_ip_density", "user_agent_dispersion",
        "bipartite_clustering_coef"
    ]
    
    X = df[feature_cols].values
    y = df["is_fraud"].values
    
    X_train, X_test, y_train, y_test, idx_train, idx_test = train_test_split(
        X, y, df.index, test_size=0.25, random_state=42, stratify=y
    )
    
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Classifiers
    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
        "Random Forest": RandomForestClassifier(n_estimators=100, max_depth=12, random_state=42, n_jobs=-1),
        "Gradient Boosting": GradientBoostingClassifier(n_estimators=100, learning_rate=0.1, max_depth=5, random_state=42),
        "Isolation Forest": IsolationForest(n_estimators=100, contamination=0.20, random_state=42)
    }
    
    results = []
    roc_data = {}
    test_df = df.loc[idx_test].copy()
    
    for name, clf in models.items():
        print(f"    - Evaluating {name}...")
        if name == "Isolation Forest":
            clf.fit(X_train_scaled)
            # IsolationForest outputs -1 for anomaly, 1 for normal
            raw_preds = clf.predict(X_test_scaled)
            y_pred = np.where(raw_preds == -1, 1, 0)
            scores = - clf.decision_function(X_test_scaled)
            # normalize scores to [0, 1]
            scores_norm = (scores - scores.min()) / (scores.max() - scores.min())
            y_prob = scores_norm
        else:
            clf.fit(X_train_scaled, y_train)
            y_pred = clf.predict(X_test_scaled)
            y_prob = clf.predict_proba(X_test_scaled)[:, 1]
            
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred)
        rec = recall_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        auc = roc_auc_score(y_test, y_prob)
        
        fpr, tpr, _ = roc_curve(y_test, y_prob)
        roc_data[name] = (fpr, tpr, auc)
        
        # Per-attack recall
        test_df[f"pred_{name}"] = y_pred
        recall_cookie = recall_score(test_df[test_df["attack_class"] == 1]["is_fraud"], test_df[test_df["attack_class"] == 1][f"pred_{name}"])
        recall_bot = recall_score(test_df[test_df["attack_class"] == 2]["is_fraud"], test_df[test_df["attack_class"] == 2][f"pred_{name}"])
        recall_sybil = recall_score(test_df[test_df["attack_class"] == 3]["is_fraud"], test_df[test_df["attack_class"] == 3][f"pred_{name}"])
        
        results.append({
            "Model": name,
            "Accuracy": round(acc, 4),
            "Precision": round(prec, 4),
            "Recall": round(rec, 4),
            "F1_Score": round(f1, 4),
            "ROC_AUC": round(auc, 4),
            "Recall_CookieStuffing": round(recall_cookie, 4),
            "Recall_BotLead": round(recall_bot, 4),
            "Recall_SybilRing": round(recall_sybil, 4)
        })
        
    metrics_df = pd.DataFrame(results)
    metrics_path = os.path.join(os.path.dirname(output_dir), "data", "ad_fraud_benchmark_metrics.csv")
    metrics_df.to_csv(metrics_path, index=False)
    print(f"[+] Saved benchmark metrics to {metrics_path}")
    print(metrics_df[["Model", "Accuracy", "Precision", "Recall", "F1_Score", "ROC_AUC"]])
    
    # -------------------------------------------------------------
    # 3. ADVERSARIAL SENSITIVITY & EVASION ANALYSIS
    # -------------------------------------------------------------
    print("[*] Running adversarial noise perturbation experiments...")
    noise_levels = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5]
    rf_clf = models["Random Forest"]
    gb_clf = models["Gradient Boosting"]
    lr_clf = models["Logistic Regression"]
    
    sensitivity_records = []
    
    for sigma in noise_levels:
        # Attacker adds noise to dwell time, click_to_conversion, and velocity to mimic humans
        X_perturbed = X_test.copy()
        if sigma > 0.0:
            # Add proportional Gaussian noise to the first 3 continuous features
            for f_idx in [0, 1, 2]:
                noise = np.random.normal(0, sigma * np.std(X_perturbed[:, f_idx]), size=len(X_perturbed))
                X_perturbed[:, f_idx] = np.clip(X_perturbed[:, f_idx] + noise, a_min=0.01, a_max=None)
                
        X_pert_scaled = scaler.transform(X_perturbed)
        
        rec_rf = recall_score(y_test, rf_clf.predict(X_pert_scaled))
        rec_gb = recall_score(y_test, gb_clf.predict(X_pert_scaled))
        rec_lr = recall_score(y_test, lr_clf.predict(X_pert_scaled))
        
        auc_rf = roc_auc_score(y_test, rf_clf.predict_proba(X_pert_scaled)[:, 1])
        auc_gb = roc_auc_score(y_test, gb_clf.predict_proba(X_pert_scaled)[:, 1])
        auc_lr = roc_auc_score(y_test, lr_clf.predict_proba(X_pert_scaled)[:, 1])
        
        sensitivity_records.append({
            "Adversarial_Noise_Sigma": sigma,
            "RF_Recall": round(rec_rf, 4),
            "RF_ROC_AUC": round(auc_rf, 4),
            "GB_Recall": round(rec_gb, 4),
            "GB_ROC_AUC": round(auc_gb, 4),
            "LR_Recall": round(rec_lr, 4),
            "LR_ROC_AUC": round(auc_lr, 4)
        })
        
    sens_df = pd.DataFrame(sensitivity_records)
    sens_path = os.path.join(os.path.dirname(output_dir), "data", "ad_fraud_sensitivity_analysis.csv")
    sens_df.to_csv(sens_path, index=False)
    print(f"[+] Saved sensitivity analysis to {sens_path}")
    
    # -------------------------------------------------------------
    # 4. PUBLICATION-GRADE FIGURES (300 DPI)
    # -------------------------------------------------------------
    print("[*] Generating publication-grade figures...")
    
    # Palette
    c_blue = "#1E3A8A"
    c_teal = "#0D9488"
    c_coral = "#E11D48"
    c_purple = "#7C3AED"
    c_gray = "#64748B"
    
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Helvetica", "Arial"]
    
    # Figure 1: 4-Panel Empirical Evaluation Figure
    fig, axes = plt.subplots(2, 2, figsize=(14, 11), dpi=300)
    
    # Panel A: ROC Curves
    ax = axes[0, 0]
    ax.plot([0, 1], [0, 1], linestyle="--", color=c_gray, alpha=0.7, label="Random Guess (AUC = 0.50)")
    ax.plot(roc_data["Gradient Boosting"][0], roc_data["Gradient Boosting"][1], color=c_coral, lw=2.2,
            label=f"Gradient Boosting (AUC = {roc_data['Gradient Boosting'][2]:.3f})")
    ax.plot(roc_data["Random Forest"][0], roc_data["Random Forest"][1], color=c_blue, lw=2.2,
            label=f"Random Forest (AUC = {roc_data['Random Forest'][2]:.3f})")
    ax.plot(roc_data["Logistic Regression"][0], roc_data["Logistic Regression"][1], color=c_teal, lw=2.0,
            label=f"Logistic Regression (AUC = {roc_data['Logistic Regression'][2]:.3f})")
    ax.plot(roc_data["Isolation Forest"][0], roc_data["Isolation Forest"][1], color=c_purple, lw=1.8, linestyle=":",
            label=f"Isolation Forest (AUC = {roc_data['Isolation Forest'][2]:.3f})")
    
    ax.set_title("(A) ROC-AUC Curves Across Detector Architectures", fontsize=12, fontweight="bold", pad=8)
    ax.set_xlabel("False Positive Rate (1 - Specificity)", fontsize=10)
    ax.set_ylabel("True Positive Rate (Recall)", fontsize=10)
    ax.set_xlim([-0.01, 1.01])
    ax.set_ylim([-0.01, 1.01])
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.legend(loc="lower right", fontsize=9, frameon=True)
    
    # Panel B: Attack-Specific Detection Recall
    ax = axes[0, 1]
    attack_labels = ["Cookie Stuffing", "Bot Lead Injection", "Collusive Sybil Ring"]
    x = np.arange(len(attack_labels))
    width = 0.22
    
    rf_rec = [metrics_df.loc[metrics_df["Model"]=="Random Forest", "Recall_CookieStuffing"].values[0],
              metrics_df.loc[metrics_df["Model"]=="Random Forest", "Recall_BotLead"].values[0],
              metrics_df.loc[metrics_df["Model"]=="Random Forest", "Recall_SybilRing"].values[0]]
    gb_rec = [metrics_df.loc[metrics_df["Model"]=="Gradient Boosting", "Recall_CookieStuffing"].values[0],
              metrics_df.loc[metrics_df["Model"]=="Gradient Boosting", "Recall_BotLead"].values[0],
              metrics_df.loc[metrics_df["Model"]=="Gradient Boosting", "Recall_SybilRing"].values[0]]
    lr_rec = [metrics_df.loc[metrics_df["Model"]=="Logistic Regression", "Recall_CookieStuffing"].values[0],
              metrics_df.loc[metrics_df["Model"]=="Logistic Regression", "Recall_BotLead"].values[0],
              metrics_df.loc[metrics_df["Model"]=="Logistic Regression", "Recall_SybilRing"].values[0]]
    
    ax.bar(x - width, rf_rec, width, label="Random Forest", color=c_blue, alpha=0.9)
    ax.bar(x, gb_rec, width, label="Gradient Boosting", color=c_coral, alpha=0.9)
    ax.bar(x + width, lr_rec, width, label="Logistic Regression", color=c_teal, alpha=0.9)
    
    ax.set_title("(B) Detection Recall Disaggregated by Attack Topology", fontsize=12, fontweight="bold", pad=8)
    ax.set_xticks(x)
    ax.set_xticklabels(attack_labels, fontsize=9.5)
    ax.set_ylabel("Classifier Recall (Sensitivity)", fontsize=10)
    ax.set_ylim([0.0, 1.08])
    ax.grid(True, axis="y", linestyle="--", alpha=0.4)
    ax.legend(loc="lower right", fontsize=9, frameon=True)
    for i in range(len(attack_labels)):
        ax.text(x[i] - width, rf_rec[i] + 0.02, f"{rf_rec[i]:.2f}", ha="center", fontsize=8, fontweight="bold")
        ax.text(x[i], gb_rec[i] + 0.02, f"{gb_rec[i]:.2f}", ha="center", fontsize=8, fontweight="bold")
        ax.text(x[i] + width, lr_rec[i] + 0.02, f"{lr_rec[i]:.2f}", ha="center", fontsize=8, fontweight="bold")
        
    # Panel C: Adversarial Evasion Sensitivity
    ax = axes[1, 0]
    ax.plot(sens_df["Adversarial_Noise_Sigma"], sens_df["GB_Recall"], marker="s", color=c_coral, lw=2.2, label="Gradient Boosting Recall")
    ax.plot(sens_df["Adversarial_Noise_Sigma"], sens_df["RF_Recall"], marker="o", color=c_blue, lw=2.2, label="Random Forest Recall")
    ax.plot(sens_df["Adversarial_Noise_Sigma"], sens_df["LR_Recall"], marker="^", color=c_teal, lw=2.0, label="Logistic Regression Recall")
    
    ax.set_title("(C) Recall Degradation Under Adversarial Feature Jitter", fontsize=12, fontweight="bold", pad=8)
    ax.set_xlabel("Adversarial Perturbation Scale ($\sigma$ noise)", fontsize=10)
    ax.set_ylabel("Aggregate Recall on Fraud", fontsize=10)
    ax.set_ylim([0.45, 1.02])
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.legend(loc="lower left", fontsize=9, frameon=True)
    
    # Panel D: Feature Importance (Random Forest Gini Impurity)
    ax = axes[1, 1]
    importances = rf_clf.feature_importances_
    clean_feature_names = [
        "Dwell Time (sec)", "Click-to-Conversion (sec)", "Touchpoint Velocity",
        "Device Entropy", "Subnet IP Density", "User-Agent Dispersion",
        "Bipartite Clustering"
    ]
    sorted_idx = np.argsort(importances)
    
    ax.barh(np.arange(len(sorted_idx)), importances[sorted_idx], color="#0284C7", alpha=0.85, height=0.6)
    ax.set_yticks(np.arange(len(sorted_idx)))
    ax.set_yticklabels([clean_feature_names[i] for i in sorted_idx], fontsize=9)
    ax.set_title("(D) Random Forest Gini Feature Importance Ranking", fontsize=12, fontweight="bold", pad=8)
    ax.set_xlabel("Normalized Gini Importance", fontsize=10)
    ax.grid(True, axis="x", linestyle="--", alpha=0.4)
    for i, idx in enumerate(sorted_idx):
        ax.text(importances[idx] + 0.005, i, f"{importances[idx]:.3f}", va="center", fontsize=8.5, fontweight="bold")
        
    plt.tight_layout()
    fig1_path = os.path.join(os.path.dirname(output_dir), "figures", "fraud_benchmark_performance.png")
    plt.savefig(fig1_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[+] Saved 4-panel figure to {fig1_path}")
    
    # -------------------------------------------------------------
    # Figure 2: Architecture & Taxonomy Vector Diagram
    # -------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(13, 7.5), dpi=300)
    ax.axis("off")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    
    # Box styles
    box_blue = dict(boxstyle="round,pad=0.6", fc="#EFF6FF", ec="#1E3A8A", lw=2)
    box_red = dict(boxstyle="round,pad=0.6", fc="#FFF1F2", ec="#E11D48", lw=2)
    box_teal = dict(boxstyle="round,pad=0.6", fc="#F0FDFA", ec="#0D9488", lw=2)
    box_slate = dict(boxstyle="round,pad=0.6", fc="#F8FAFC", ec="#475569", lw=1.5)
    
    # Title
    ax.text(50, 94, "Taxonomy of Affiliate Fraud Attacks & Pipeline Detection Topology",
            ha="center", va="center", fontsize=14, fontweight="bold", color="#0F172A")
    ax.text(50, 90, "Ground-Truth Verification Engine vs. Adversarial Multi-Vector Traffic Injection",
            ha="center", va="center", fontsize=10.5, color="#475569", style="italic")
    
    # Left: Attack Vectors
    ax.text(18, 76, "INCOMING TRAFFIC VECTORS", ha="center", va="center", fontsize=11, fontweight="bold", color="#1E293B")
    ax.text(18, 64, "1. Cookie Stuffing\n- Instant redirect drops\n- Zero dwell time (<1s)\n- Burst velocity spikes",
            ha="center", va="center", fontsize=9, bbox=box_red)
    ax.text(18, 44, "2. Bot Lead Injection\n- Headless browser agents\n- Fixed robotic dwell pacing\n- Datacenter subnet clustering",
            ha="center", va="center", fontsize=9, bbox=box_red)
    ax.text(18, 24, "3. Collusive Sybil Rings\n- Closed bipartite referral graphs\n- Circular beneficiary routing\n- Human-mimicking dwell jitter",
            ha="center", va="center", fontsize=9, bbox=box_red)
    ax.text(18, 8, "0. Legitimate Shoppers\n- High organic dwell entropy\n- Dispersed subnets & devices",
            ha="center", va="center", fontsize=9, bbox=box_blue)
            
    # Center: Feature Extraction Telemetry
    ax.text(50, 76, "EDGE TELEMETRY & EXTRACTION", ha="center", va="center", fontsize=11, fontweight="bold", color="#1E293B")
    ax.text(50, 46, "Seven-Dimensional Feature Vector\n\n"
                    r"• Dwell Time ($t_{\mathrm{dwell}}$)" "\n"
                    r"• Click-to-Conversion ($t_{\mathrm{c2c}}$)" "\n"
                    r"• Touchpoint Velocity ($v_{\mathrm{touch}}$)" "\n"
                    r"• Canvas Device Entropy ($H_{\mathrm{device}}$)" "\n"
                    r"• Subnet Bipartite Density ($D_{\mathrm{IP}}$)" "\n"
                    r"• User-Agent Dispersion ($U_{\mathrm{disp}}$)" "\n"
                    r"• Bipartite Clustering Coef ($C_{\mathrm{bip}}$)",
            ha="center", va="center", fontsize=9.5, bbox=box_slate)
            
    # Right: Classification & Escrow Quarantine
    ax.text(82, 76, "DISPOSITION & RISK ENGINE", ha="center", va="center", fontsize=11, fontweight="bold", color="#1E293B")
    ax.text(82, 60, "Trained Ensemble Classifier\n\n"
                    r"• Gradient Boosting ($P_{\mathrm{fraud}}$)" "\n"
                    "• Random Forest Validation\n"
                    "• Graph Density Isolation\n\n"
                    r"Decision Boundary: $P_{\mathrm{risk}} \geq 0.50$",
            ha="center", va="center", fontsize=9.5, bbox=box_teal)
            
    ax.text(82, 28, "Contractual Settlement Layer\n\n"
                    r"• $P_{\mathrm{risk}} < 0.20$: Direct Settlement" "\n"
                    r"• $0.20 \leq P_{\mathrm{risk}} < 0.50$: 30-Day Escrow" "\n"
                    r"• $P_{\mathrm{risk}} \geq 0.50$: Clawback Penalty" "\n"
                    r"  (Becker Deterrence: $d \cdot \lambda \geq w$)",
            ha="center", va="center", fontsize=9.5, bbox=box_blue)
            
    # Arrows
    arrow_props = dict(facecolor="#475569", edgecolor="#334155", width=1.5, headwidth=7)
    ax.annotate("", xy=(34, 46), xytext=(28, 46), arrowprops=arrow_props)
    ax.annotate("", xy=(66, 46), xytext=(60, 46), arrowprops=arrow_props)
    
    fig2_path = os.path.join(os.path.dirname(output_dir), "figures", "figure_fraud_attack_taxonomy.png")
    plt.savefig(fig2_path, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"[+] Saved taxonomy diagram to {fig2_path}")
    print("[*] Benchmark simulation and figure generation complete!")

if __name__ == "__main__":
    run_simulation()
