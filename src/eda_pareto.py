from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "raw" / "df.csv"
PROC_DIR = ROOT / "data" / "processed"
FIG_DIR = ROOT / "reports" / "figures"

PROC_DIR.mkdir(parents=True, exist_ok=True)
FIG_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(RAW_PATH)

# Parse timestamps safely (day-first format observed in sample)
reported = pd.to_datetime(df["Issue_reported at"], format="%d-%m-%Y %H:%M", errors="coerce")
responded = pd.to_datetime(df["issue_responded"], format="%d-%m-%Y %H:%M", errors="coerce")
df["response_minutes"] = (responded - reported).dt.total_seconds() / 60.0

# Order-level repeat proxy (only where Order_id is present)
order_counts = df["Order_id"].dropna().value_counts()
df["order_contact_count"] = df["Order_id"].map(order_counts)
df["is_repeat_order_proxy"] = np.where(df["Order_id"].notna(), df["order_contact_count"] > 1, np.nan)

# CSAT numeric & low-CSAT flag (<= 3 as friction proxy; verify distribution in output)
df["csat_num"] = pd.to_numeric(df["CSAT Score"], errors="coerce")
df["is_low_csat"] = df["csat_num"] <= 3

# 1. Pareto table on Sub-category
sub_pareto = (
    df.groupby(["category", "Sub-category"], dropna=False)
    .agg(
        tickets=("Unique id", "count"),
        low_csat_rate=("is_low_csat", "mean"),
        mean_csat=("csat_num", "mean"),
        median_resp_min=("response_minutes", "median"),
    )
    .sort_values("tickets", ascending=False)
    .reset_index()
)
sub_pareto["share_pct"] = sub_pareto["tickets"] / len(df) * 100
sub_pareto["cum_share_pct"] = sub_pareto["share_pct"].cumsum()
sub_pareto.to_csv(PROC_DIR / "pareto_subcategory.csv", index=False)

# 2. Segment summary (Shift x Tenure)
seg_summary = (
    df.groupby(["Agent Shift", "Tenure Bucket"], dropna=False)
    .agg(
        tickets=("Unique id", "count"),
        agents=("Agent_name", "nunique"),
        mean_csat=("csat_num", "mean"),
        low_csat_rate=("is_low_csat", "mean"),
        median_resp_min=("response_minutes", "median"),
        repeat_order_rate=("is_repeat_order_proxy", "mean"),
    )
    .sort_values("low_csat_rate", ascending=False)
    .reset_index()
)
seg_summary.to_csv(PROC_DIR / "segment_summary.csv", index=False)

# 3. Top-10 Pareto chart
top10 = sub_pareto.head(10).copy()
fig, ax1 = plt.subplots(figsize=(11, 5.5))
x = np.arange(len(top10))
ax1.bar(x, top10["tickets"], color="#2b5c8f", label="Tickets")
ax1.set_ylabel("Ticket Volume")
ax1.set_xticks(x)
ax1.set_xticklabels(top10["Sub-category"], rotation=30, ha="right")

ax2 = ax1.twinx()
ax2.plot(x, top10["cum_share_pct"], color="#d95f02", marker="o", linewidth=2, label="Cumulative % of Total")
ax2.axhline(80, color="#888888", linestyle="--", linewidth=1)
ax2.set_ylabel("Cumulative Share of Total (%)")
ax2.set_ylim(0, 105)

plt.title("Top 10 Sub-categories — Volume & Cumulative Share")
plt.tight_layout()
plt.savefig(FIG_DIR / "pareto_top10_subcategory.png", dpi=150)
plt.close()

print("Rows:", len(df), "| Unique agents:", df["Agent_name"].nunique(), "| Supervisors:", df["Supervisor"].nunique())
print("CSAT value counts:\n", df["csat_num"].value_counts().sort_index())
print("Negative/invalid response_minutes count:", (df["response_minutes"] < 0).sum())
print("\nTop 8 Sub-categories:\n", sub_pareto.head(8).to_string(index=False))
print("\nWorst Shift x Tenure segments by low-CSAT rate:\n", seg_summary.head(8).to_string(index=False))
