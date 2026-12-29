<p align="right">
  <strong>🌐 Language:</strong> <strong>🇬🇧 English</strong> | <a href="README.tr.md">🇹🇷 Türkçe</a>
</p>

# 📞 Call Center Operations, QA & Agent Performance Optimization

<p>
  <img src="https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/Framework-DMAIC-2f855a" alt="Framework DMAIC">
  <img src="https://img.shields.io/badge/ML-Scikit--Learn%20%7C%20XGBoost-F7931E" alt="ML Scikit-Learn XGBoost">
  <img src="https://img.shields.io/badge/Notebook-0%20Errors%20%7C%2015%20Visuals-2b6cb0" alt="Notebook 0 Errors 15 Visuals">
  <a href="https://www.linkedin.com/in/yesilyurt-murat"><img src="https://img.shields.io/badge/LinkedIn-Murat%20Ye%C5%9Filyurt-0A66C2?logo=linkedin&logoColor=white" alt="LinkedIn Murat Yeşilyurt"></a>
</p>

> An end-to-end **Contact Center Supervisor & Quality Assurance (QA)** case study built with the **DMAIC** framework. Structured like an executive presentation: **Business Question → Visual Proof → Clear Finding → Immediate Action.**

> **📑 Executive Presentation (16 Slides):** [View PDF (EN)](https://myslyurt.github.io/call-center-dmaic-pilot/docs/Call_Center_DMAIC_EN.pdf) · [Download PowerPoint (EN)](docs/Call_Center_DMAIC_EN.pptx) · [Türkçe Sunum (PDF)](https://myslyurt.github.io/call-center-dmaic-pilot/docs/Call_Center_DMAIC_TR.pdf) · [Türkçe Sunum (PPTX)](docs/Call_Center_DMAIC_TR.pptx)

## 🎯 Executive Summary

Across **5,000 Q1 2021 calls** (Jan 1 – Mar 31, 2021), this project audits data reliability, uncovers staffing bottlenecks, tests common call-center assumptions, evaluates AI readiness honestly, and delivers ready-to-use QA audit lists.

| Key Metric | Status | Q1 2021 Verified Result |
| :--- | :---: | :--- |
| **Total / Answered / Abandoned** | Exact | **5,000** total · **4,054** answered (**81.08%**) · **946** abandoned (**18.92%**) |
| **Speed of Answer (ASA)** | Exact | Avg **67.52s** · 10% wait **114s+** · 5% wait **120s+** |
| **Service Level (80/20 Target)** | Derived | `≤20s`: **9.2%** · `≤30s`: **18.5%** · `≤60s`: **44.3%** · `≤90s`: **69.6%** |
| **Customer Satisfaction (CSAT)** | Exact | Avg **3.40 / 5** · Happy (`4–5`): **49.9%** · Unhappy (`1–2`): **20.1%** (**417** `1-star` calls) |
| **Resolution Rate (FCR Proxy)** | Proxy\* | **89.9%** (`3,646 / 4,054`) — *cannot track repeat callers without `Customer Id`* |
| **Talk Time (AHT Proxy)** | Proxy\* | Avg **224.92s** (`30s–420s`) — *excludes Hold Time & After-Call Work (ACW)* |
| **Shrinkage / Occupancy** | Unavailable\* | *Not invented — requires WFM roster, breaks, training, leave & agent-state logs* |

## 📂 Dataset Source & Transparency

* **Source:** Public **PwC Switzerland Virtual Case Experience — Call Center Dataset** ([`01 Call-Center-Dataset.xlsx`](https://github.com/globalsmile/Call-Center-Analysis/blob/main/01%20Call-Center-Dataset.xlsx)) — **5,000 calls, 10 columns**, zero real customer PII.
* **Real or Synthetic?** Wait times (`10–125s`) and talk durations (`30–420s`) are nearly flat/uniform, and satisfaction scores do not drop on unresolved calls—hallmarks of a **simulated training dataset**.
* **Why this project matters:** Real CRM logs cannot be shared publicly (KVKK/GDPR). The goal is to demonstrate **how a disciplined Supervisor/QA leader questions data, avoids analytical traps, and drives practical decisions**.

## 🧭 Executive Story: Question → Proof → Action

### 🔍 1. Can we trust the raw data, and are the 946 blank rows errors?

<p align="center"><img src="reports/figures/01_distribution_and_outliers.png" width="70%" alt="Distribution and Outliers"></p>

> **💡 Finding:** **No.** Every single one of those **946 blank rows (18.92%)** is a caller who hung up before reaching an agent (`Answered = N`). Wait and talk times also follow a flat simulated pattern with **zero extreme outliers**.
>
> **✅ Action:** Keep abandoned calls in a separate queue view instead of filling blanks with `0`, which would falsely make wait times look much faster than reality.

### 📊 2. Where do we stand today, and which topics need peer mentoring?

<p align="center"><img src="reports/figures/02_executive_kpi_overview.png" width="70%" alt="Executive KPI Overview"></p>

<p align="center"><img src="reports/figures/03_correlation_and_topic_heatmaps.png" width="70%" alt="Correlation and Topic Heatmaps"></p>

> **💡 Finding:** **81.1%** of calls are answered, **89.9%** are marked resolved, and average satisfaction is **3.40 / 5** (including **417** one-star calls). Across the team, simple call numbers barely move together.
>
> **✅ Action:** Use the **Agent × Topic** heatmap for supportive peer mentoring—pair **Martha (`3.59`)** with **Joe (`3.22`)** on *Streaming*, and share **Dan's (`3.60`)** *Technical Support* approach.

### 📅 3. Which week slipped, and when are we losing the most callers?

<p align="center"><img src="reports/figures/04_weekly_kpi_trends.png" width="70%" alt="Weekly KPI Trends"></p>

<p align="center"><img src="reports/figures/06_day_hour_abandonment_heatmap.png" width="70%" alt="Day Hour Abandonment Heatmap"></p>

> **💡 Finding:** **Feb 15** was the weakest full week (resolution dipped to **85.85%**, CSAT to **3.27**), whereas **Jan 25** handled the highest volume (**434 calls**) with the lowest abandonment (**15.90%**). Real daytime bottlenecks hit **Mon 14:00 (28.6%)**, **Thu 15:00 (27.3%)**, **Fri 15:00 (27.1%)**, and **Sun 12:00 (25.8%)**. *(The dark-red `50%` cells at 18:00 represent only 2 calls each and are excluded.)*
>
> **✅ Action:** Protect peak daytime slots from meetings and offline training, and investigate the Feb 15 week for system or schedule disruptions.

### ⏱️ 4. Are we meeting the 80/20 speed standard, and what is the hidden cost of lost calls?

<p align="center"><img src="reports/figures/12_sla_ladder_and_friction.png" width="70%" alt="SLA Ladder and Friction"></p>

<p align="center"><img src="reports/figures/15_shift_and_wave_effect.png" width="70%" alt="Shift and Wave Effect"></p>

> **💡 Finding:** Only **9.2%** of calls are answered within **20 seconds**, leaving **35 of 36** weekly scorecard cells in **`RED`**—a **systemic capacity issue**, not an agent issue. Nearly **1 in 10 callers (`9.4%`)** waits longer than they talk (*Admin Support: 10.4%*, *Payment: 10.1%*), and **Midday (`12–14`)** has the highest unhappy-caller share (**21.8%**). If just **25%** of the 946 abandoned callers retry once, that creates **~236 extra repeat calls (~14.7 talk hours)**.
>
> **✅ Action:** Stagger midday breaks and shift simple *Admin* and *Payment* requests toward self-service / IVR so queues move faster.

### 🧪 5. Does +30 extra seconds improve resolution, and does `Resolved` guarantee high CSAT?

<p align="center"><img src="reports/figures/08_feature_engineering_insights.png" width="70%" alt="Feature Engineering Insights"></p>

<p align="center"><img src="reports/figures/10_talk_duration_vs_fcr.png" width="70%" alt="Talk Duration vs FCR"></p>

<p align="center"><img src="reports/figures/11_fcr_vs_csat.png" width="70%" alt="FCR vs CSAT"></p>

> **💡 Finding:** **No to both.** Giving agents +30 more seconds barely moves resolution (`89.94% → 89.99%`, **+0.05 pts**) while costing **~33.8 extra agent hours**. In this simulated dataset, calls marked *Resolved* also share virtually the same satisfaction mix as unresolved calls.
>
> **✅ Action:** Do not loosen talk-time targets blindly—invest in clearer guides for *Streaming* (**88.4%** resolved) and add `Customer Id` repeat-call tracking in live systems. *(Technical note: `Talk +30s` `p = 0.6647`; `Resolved vs. CSAT` `p = 0.8080`; 9 of 10 features tested `p > 0.05`.)*

### 👥 6. Is team performance a discipline problem or a coaching opportunity?

<p align="center"><img src="reports/figures/05_agent_performance_quadrant.png" width="70%" alt="Agent Performance Quadrant"></p>

<p align="center"><img src="reports/figures/14_agent_workload_and_csat_balance.png" width="70%" alt="Agent Workload and CSAT Balance"></p>

> **💡 Finding:** Everyone performs within a very tight band: resolution sits at **88.9%–90.6%**, CSAT at **3.33–3.47**, and quarterly talk load spans only **4.0 hours** (**Jim: 34.0 hrs** vs. **Stewart: 30.0 hrs**). No agent is unfairly overloaded.
>
> **✅ Action:** Skip disciplinary warnings and focus on supportive coaching—highlight **Martha (`+34.4 pts` Net Balance)** and **Dan (`+31.5 pts` while carrying `33.6 hrs`)**, and hold side-by-side listening with **Joe (`+25.8 pts`)**.

### 🤖 7. Can AI predict unhappy calls ahead of time, and what should QA audit tomorrow?

<p align="center"><img src="reports/figures/07_ml_roc_comparison.png" width="70%" alt="ML ROC Comparison"></p>

<p align="center"><img src="reports/figures/09_kmeans_call_archetypes.png" width="70%" alt="K-Means Call Archetypes"></p>

<p align="center"><img src="reports/figures/13_qa_red_flags.png" width="70%" alt="QA Red Flags"></p>

> **💡 Finding:** Basic call logs (wait time, hour, topic) alone cannot predict low ratings—and our AI models honestly confirmed that. However, behavioral grouping immediately isolated **754 Priority QA Audit calls** (avg **1.45/5 CSAT**) and **126 rule-based red flags** (*33 rushed closures*, *93 long unresolved calls*).
>
> **✅ Action:** Hold off on deploying an unreliable AI alert on basic logs—collect real satisfaction drivers (*hold time, transfers, repeat callers, QA scores, call tone*) first. Meanwhile, QA can immediately audit the ready-to-use `qa_red_flag_audit_list.csv` list.
>
> *(Technical note: All 4 leak-free 5-Fold CV classifiers stayed near random chance — `Test ROC-AUC: 0.471–0.513`; post-call triage used `K-Means, k=4` — `Silhouette: 0.275`.)*

## 🛡️ Control Phase: Balanced Scorecard & Data Governance

* **Avoid Gaming Metrics (Goodhart's Law):** Never bonus agents on speed or a `"Resolved"` checkbox alone—that drives rushed closures (**33 flagged calls**). Always manage with a **Balanced Scorecard** (`True FCR + CSAT + QA Audit + AHT`).
* **Setting Realistic FCR Goals:** A **~78%+** minimum target makes sense for *true* FCR (tracking repeat callers over 7–14 days). Here, `89.9%` is only a self-reported proxy without `Customer Id`.
* **Next Data to Collect in Live Operations:** `Customer Id`, `Hold Time`, `ACW`, `Transfer Count`, `WFM Shrinkage`, `QA Rubric Scores`, and `Call Transcript Sentiment`.

## 📁 Project Structure & How to Run

```text
call-center-dmaic-pilot/
├── data/
│   ├── raw/df.xlsx                              # Untouched raw dataset
│   └── processed/
│       ├── call_center_answered_fe.csv          # Cleaned & feature-engineered calls
│       ├── weekly_kpi_scorecard.csv             # Weekly KPI report
│       ├── weekly_kpi_rag_control.csv           # Weekly Red/Amber/Green alarm table
│       ├── agent_performance_summary.csv        # Agent KPI summary
│       ├── agent_workload_and_consistency.csv   # Talk hours, CSAT Std & Net Balance
│       └── qa_red_flag_audit_list.csv           # 126 priority QA calls
├── docs/
│   ├── Call_Center_DMAIC_EN.pdf                 # English executive deck (GitHub preview)
│   ├── Call_Center_DMAIC_EN.pptx                # English executive deck (editable)
│   ├── Call_Center_DMAIC_TR.pdf                 # Turkish executive deck (GitHub preview)
│   └── Call_Center_DMAIC_TR.pptx                # Turkish executive deck (editable)
├── notebooks/
│   └── dmaic_pilot_main.ipynb                   # Complete 58-cell DMAIC notebook (0 errors)
├── reports/figures/                             # 15 high-res (300 DPI) visuals
├── requirements.txt
├── README.md
└── README.tr.md
```

```bash
git clone https://github.com/myslyurt/call-center-dmaic-pilot.git
cd call-center-dmaic-pilot
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook notebooks/dmaic_pilot_main.ipynb
```

## 👤 Author & Contact

**Murat Yeşilyurt**  
- **LinkedIn:** [linkedin.com/in/yesilyurt-murat](https://www.linkedin.com/in/yesilyurt-murat)  
- **GitHub Repo:** [github.com/myslyurt/call-center-dmaic-pilot](https://github.com/myslyurt/call-center-dmaic-pilot)