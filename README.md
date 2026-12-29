<p align="right">
  <strong>🌐 Language:</strong> 🇬🇧 English | <a href="README.tr.md">🇹🇷 Türkçe</a>
</p>

# 📞 Call Center Operations, QA & Agent Performance Optimization (DMAIC)

<p>
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/Framework-DMAIC-2f855a" alt="Framework DMAIC">
  <img src="https://img.shields.io/badge/ML-Scikit--Learn%20%7C%20XGBoost-F7931E" alt="ML Scikit-Learn XGBoost">
  <img src="https://img.shields.io/badge/Notebook-0%20Errors%20%7C%2015%20Visuals-2b6cb0" alt="Notebook 0 Errors 15 Visuals">
</p>

An end-to-end **DMAIC** (Define, Measure, Analyze, Improve, Control) analytics and machine learning portfolio project built from the perspective of a **Contact Center Supervisor & Quality Assurance (QA) Lead**. Every step follows a **Question → Visual Proof → Verified Answer → Operational Action** flow so both technical teams and non-technical stakeholders (HR, Operations Managers, QA Leads) can read the full story effortlessly.

---

## 🎯 Executive Summary
Analyzing **5,000 Q1 2021 call records** (Jan 1 – Mar 31, 2021), this project audits structural data quality, builds a weekly RAG control scorecard, maps WFM abandonment hotspots, tests operational myths statistically, benchmarks leak-free ML classifiers, and isolates post-call QA triage lists.

| Key Metric | Status | Q1 2021 Verified Result |
| :--- | :---: | :--- |
| **Total / Answered / Abandoned** | Exact | **5,000** total · **4,054** answered (**81.08%**) · **946** abandoned (**18.92%**) |
| **ASA (Speed of Answer)** | Exact | Mean **67.52s** · Median **68.00s** · P90 **114.0s** · P95 **120.0s** |
| **Industry SLA Ladder (80/20)** | Derived | `≤20s`: **9.2%** · `≤30s`: **18.5%** · `≤60s`: **44.3%** · `≤90s`: **69.6%** |
| **CSAT (1–5) & Net Balance** | Exact | Mean **3.40** · Top-2 Box (`4–5`): **49.9%** · Low-CSAT (`1–2`): **20.1%** (**417** `1-star` calls) |
| **Resolution Rate (FCR Proxy)** | Proxy* | **89.9%** (`3,646 / 4,054`) — *excludes repeat callers (`Customer Id` missing)* |
| **Talk Duration (AHT Proxy)** | Proxy* | Mean **224.92s** (`30s–420s`) — *excludes Hold Time & After-Call Work (ACW)* |
| **Shrinkage / Occupancy** | Missing* | *Not fabricated — requires WFM roster, breaks, training, absenteeism & state logs* |

---

## 📂 Dataset Source & Synthetic Nature
- **Source:** Publicly available **PwC Switzerland Virtual Case Experience — Call Center Dataset** ([`01 Call-Center-Dataset.xlsx`](https://github.com/globalsmile/Call-Center-Analysis/blob/main/01%20Call-Center-Dataset.xlsx)), containing **5,000 call records and 10 columns** covering **January 1 – March 31, 2021** (no real customer PII).
- **Is it real or synthetic?** It exhibits strong characteristics of a **simulated/synthetic training dataset**—specifically near-uniform wait times (`10–125s`, `Skew = 0.01`) and talk durations (`30–420s`, `Skew = -0.02`), as well as statistically independent `CSAT` vs. `Resolved` outcomes (`p = 0.8080`).
- **Why this dataset is used:** Real enterprise CRM logs cannot be shared publicly due to privacy laws (KVKK/GDPR). The purpose of this project is to demonstrate **end-to-end DMAIC methodology, data skepticism, leak-free ML discipline, and Supervisor/QA decision-making**—never to force artificial correlations onto simulated data.

---
## 🧭 Cause-and-Effect Story: Question → Proof → Action

### 1. Is the dataset healthy, and are the 946 missing values errors?

<p align="center"><img src="reports/figures/01_distribution_and_outliers.png" width="95%" alt="reports/figures/01_distribution_and_outliers.png"></p>

- **Answer:** **No.** All **946 nulls (18.92%)** belong strictly to **abandoned calls (`Answered = N`)**. Wait (`10–125s`, `Skew = 0.01`) and talk times (`30–420s`, `Skew = -0.02`) are near-uniform—a classic hallmark of simulated training datasets.
- **Action:** Preserved as operational nulls (`df1` vs `df_answered`) rather than corrupting KPIs with `fillna(0)`.

### 2. What is the overall baseline, and do operational metrics move together?

<p align="center"><img src="reports/figures/02_executive_kpi_overview.png" width="95%" alt="reports/figures/02_executive_kpi_overview.png"></p>

<p align="center"><img src="reports/figures/03_correlation_and_topic_heatmaps.png" width="95%" alt="reports/figures/03_correlation_and_topic_heatmaps.png"></p>

- **Answer:** **81.1%** answered, **89.9%** resolved (FCR proxy), **3.40** mean CSAT (**417** `1-star` calls). All independent metric pairs show near-zero Spearman correlation (`-0.03` to `+0.01`). *(The `-0.86` correlation between `Speed of answer` and `SLA_60s_Flag` is purely definitional.)*
- **Action:** Used the **Agent × Topic CSAT matrix** for peer mentoring (*Streaming*: **Martha `3.59`** → **Joe `3.22`**; *Tech Support*: **Dan `3.60`**; *Contract*: **Diane `3.49`**).

### 3. Which weeks slipped, and where are the WFM abandonment peaks?

<p align="center"><img src="reports/figures/04_weekly_kpi_trends.png" width="95%" alt="reports/figures/04_weekly_kpi_trends.png"></p>

<p align="center"><img src="reports/figures/06_day_hour_abandonment_heatmap.png" width="95%" alt="reports/figures/06_day_hour_abandonment_heatmap.png"></p>

- **Answer:** **`2021-02-15`** dipped sharply (Resolution **`85.85%`**, CSAT **`3.27`**), while **`2021-01-25`** achieved the lowest abandonment (**`15.90%`**) on peak volume (**434** calls). Daytime peaks: **Mon 14:00 (28.6%)**, **Thu 15:00 (27.3%)**, **Fri 15:00 (27.1%)**, **Sun 12:00 (25.8%)**. *(Edge-hour `18:00` `50%` cells have only `n=2` calls.)*
- **Action:** Move offline training and huddles out of peak windows, exclude tiny `18:00` edge samples, and audit `2021-02-15` for disruptions.

### 4. Is the team meeting the 80/20 SLA, and what is the hidden abandonment cost?

<p align="center"><img src="reports/figures/12_sla_ladder_and_friction.png" width="95%" alt="reports/figures/12_sla_ladder_and_friction.png"></p>

<p align="center"><img src="reports/figures/15_shift_and_wave_effect.png" width="95%" alt="reports/figures/15_shift_and_wave_effect.png"></p>

- **Answer:** **No.** `≤20s` SLA is only **`9.2%`** (`35/36` weekly RAG cells are **`RED`**); **`9.4%`** of callers wait longer than they talk (`Admin Support 10.4%`, `Payment 10.1%`). Midday (`12–14`) carries the highest Low-CSAT (**`21.8%`**). At a **25%** retry assumption, 946 abandoned calls trigger **~236 extra repeat calls (`~14.7` talk hrs)**; at **40%**, **~378 calls (`~23.6` hrs)**.
- **Action:** Re-balance midday breaks and deflect `Admin Support` & `Payment related` to self-service/IVR.

### 5. Do engineered features separate CSAT, does +30s improve FCR, and does CSAT follow `Resolved`?

<p align="center"><img src="reports/figures/08_feature_engineering_insights.png" width="95%" alt="reports/figures/08_feature_engineering_insights.png"></p>

<p align="center"><img src="reports/figures/10_talk_duration_vs_fcr.png" width="95%" alt="reports/figures/10_talk_duration_vs_fcr.png"></p>

<p align="center"><img src="reports/figures/11_fcr_vs_csat.png" width="95%" alt="reports/figures/11_fcr_vs_csat.png"></p>

- **Answer:** **No.** Wait buckets (`≤30s`: `3.43` vs `>90s`: `3.43`) and `Wait-to-Talk Ratio` (~`0.30` across all ratings) show no meaningful split; **9 of 10** tested features have **`p > 0.05`**. Extending talk time `225s → 255s (+30s)` shifts resolution by just **`+0.05 pp` (`p = 0.6647`)** while burning **~33.8 extra agent hours**. CSAT does not differ between `Resolved = Y` and `N` (**`p = 0.8080`**).
- **Action:** Do **not** loosen AHT globally; track true repeat-contact FCR via `Customer Id` and refresh knowledge-base scripts (`Streaming`: `88.4%` resolved).

### 6. Is agent performance a discipline gap or a coaching opportunity?

<p align="center"><img src="reports/figures/05_agent_performance_quadrant.png" width="95%" alt="reports/figures/05_agent_performance_quadrant.png"></p>

<p align="center"><img src="reports/figures/14_agent_workload_and_csat_balance.png" width="95%" alt="reports/figures/14_agent_workload_and_csat_balance.png"></p>

- **Answer:** **Narrow spread (`p = 0.85`).** Resolution sits between **`88.9%–90.6%`**, CSAT between **`3.33–3.47`**, and quarterly talk load spans only **`4.0 hours`** (`30.0–34.0 hrs`).
- **Action:** Replace warnings with fair, targeted coaching (*Joe* `+25.8 pts` Net Balance, *Martha* `+34.4 pts`, *Dan* `+31.5 pts` on `33.6 hrs`).

### 7. Can ML predict Low-CSAT, and which calls should QA audit first?

<p align="center"><img src="reports/figures/07_ml_roc_comparison.png" width="95%" alt="reports/figures/07_ml_roc_comparison.png"></p>

<p align="center"><img src="reports/figures/09_kmeans_call_archetypes.png" width="95%" alt="reports/figures/09_kmeans_call_archetypes.png"></p>

<p align="center"><img src="reports/figures/13_qa_red_flags.png" width="95%" alt="reports/figures/13_qa_red_flags.png"></p>

| Model (Target: `Is_Low_CSAT`) | 5-Fold CV AUC (Mean ± Std) | Holdout Test AUC | Test Precision | Test Recall | Test F1 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Decision Tree** | `0.50 ± 0.03` | `0.471` | `0.19` | `0.71` | `0.30` |
| **Random Forest** | `0.50 ± 0.04` | `0.504` | `0.21` | `0.17` | `0.19` |
| **Logistic Regression** | `0.49 ± 0.03` | `0.498` | `0.20` | `0.49` | `0.29` |
| **XGBoost** | `0.48 ± 0.03` | `0.513` | `0.21` | `0.42` | `0.28` |

- **Answer:** Supervised models sit at random chance (**`Test ROC-AUC: 0.471–0.513`**), proving metadata alone cannot predict CSAT. However, **K-Means (`k=4`, `Silhouette = 0.275`)** isolated **`754` Priority QA Audit calls (`18.6%`, `1.45` CSAT)** and rule-based triage surfaced **`126` red-flag calls** (**`33`** Premature Closures + **`93`** Long Unresolved).
- **Action:** **Executive "No-Go"** on deploying an AI CSAT alert yet—collect live interaction/friction signals first. Meanwhile, audit `qa_red_flag_audit_list.csv`.

---

## 🛡️ Control Phase: Balanced Scorecard & Data Governance
- **Goodhart's Law Guardrail:** Never incentivize agents on AHT or `Resolved = Y` alone—that drives **Premature Closures (`33` flagged calls)**. Always manage with a **Balanced Scorecard** (`True FCR + CSAT + QA Rubric + AHT`).
- **True FCR Target (`~78%`) vs. Proxy (`~90%`):** A `~78%` minimum is a strong benchmark for *true* FCR, but this dataset's `89.9%` `Resolved` rate excludes repeat callers. Linking **`Customer Id`** is mandatory before setting contractual FCR targets.
- **Live Data Wishlist Before ML Retraining:** `Customer Id` (repeat calls), `Hold Time` & `ACW` (true AHT), `Transfer Count`, `WFM Shrinkage/Roster`, `QA Rubric Scores`, and `Call Transcript Sentiment`.

---

## 📁 Project Structure & How to Run
```text
call-center-dmaic-pilot/
├── data/
│   ├── raw/
│   │   └── df.xlsx                              # Untouched raw PwC Switzerland dataset
│   └── processed/
│       ├── call_center_answered_fe.csv          # Cleaned & feature-engineered answered calls
│       ├── weekly_kpi_scorecard.csv             # Weekly operational KPI table
│       ├── weekly_kpi_rag_control.csv           # Weekly Red/Amber/Green SOP control table
│       ├── agent_performance_summary.csv        # Agent KPI summary
│       ├── agent_workload_and_consistency.csv   # Talk hours, CSAT Std & Net Balance
│       └── qa_red_flag_audit_list.csv           # 126 priority rule-based QA audit calls
├── notebooks/
│   └── dmaic_pilot_main.ipynb      # Complete 58-cell DMAIC notebook (0 errors)
├── reports/figures/                             # 15 high-res (300 DPI) executive visuals
├── requirements.txt
├── README.md                                    # English documentation
└── README.tr.md                                 # Turkish documentation
```

```bash
git clone <your-repo-url>
cd call-center-dmaic-pilot
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook notebooks/dmaic_pilot_main.ipynb
```