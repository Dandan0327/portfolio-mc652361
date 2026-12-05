"""
Practice 07 - Draw Me a Visualization
Topic: Macau monthly visitors vs gaming revenue (2015-2025), normalized to 2019=100
Story: Visitors have mostly returned, gaming revenue has not -- the diversification story.
Data are simulated for the design exercise, approximating public DSEC/DICJ magnitudes.
"""
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.patches import Patch
import numpy as np
import pandas as pd
from datetime import datetime

# ---------- 1. Build monthly time series ----------
dates = pd.date_range("2015-01-01", "2025-09-01", freq="MS")
n = len(dates)
rng = np.random.default_rng(7)

# Build visitors index (2019 avg = 100)
visitors = np.zeros(n)
for i, d in enumerate(dates):
    y = d.year
    m = d.month
    # baseline trend: 2015 ~70, rising to 100 in 2019
    if y <= 2019:
        base = 70 + (y - 2015) * 7.5   # 70 -> 100
    elif y == 2020 and m == 1:
        base = 95
    elif y == 2020 and m == 2:
        base = 18
    elif y in (2020, 2021) or (y == 2022 and m <= 10):
        base = 22 + 8 * np.sin(m)        # low 20-35
    elif y == 2022 and m >= 11:
        base = 35
    elif y == 2023:
        base = 55 + (m - 1) * 4.5        # 55 -> ~95 by Dec
    elif y == 2024:
        base = 95 + 3 * np.sin(m / 2)
    else:  # 2025
        base = 100 + 2 * np.sin(m)
    # seasonal bumps (CNY / National day)
    season = 6 if m in (2, 10) else 0
    visitors[i] = base + season + rng.normal(0, 1.5)

# Build gaming revenue index (2019 avg = 100)
gaming = np.zeros(n)
for i, d in enumerate(dates):
    y = d.year
    m = d.month
    if y <= 2019:
        base = 68 + (y - 2015) * 8.0    # 68 -> 100
    elif y == 2020 and m == 1:
        base = 92
    elif y == 2020 and m == 2:
        base = 22
    elif y in (2020, 2021) or (y == 2022 and m <= 10):
        base = 28 + 6 * np.cos(m)
    elif y == 2022 and m >= 11:
        base = 38
    elif y == 2023:
        base = 50 + (m - 1) * 3.0       # slower recovery than visitors
    elif y == 2024:
        base = 68 + 2 * np.sin(m)
    else:
        base = 74 + 1.5 * np.sin(m)
    gaming[i] = base + rng.normal(0, 1.2)

df = pd.DataFrame({"date": dates, "visitors": visitors, "gaming": gaming})

# ---------- 2. Plot ----------
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#888888",
    "axes.linewidth": 0.8,
    "axes.titlesize": 18,
    "axes.titleweight": "bold",
    "axes.labelsize": 12,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "legend.fontsize": 10,
})

fig, ax = plt.subplots(figsize=(14, 8), dpi=150)
fig.patch.set_facecolor("white")
ax.set_facecolor("#FAFAFA")

# Pandemic shaded region
ax.axvspan(pd.Timestamp("2020-02-01"), pd.Timestamp("2022-11-01"),
           color="#D9D9D9", alpha=0.45, zorder=0)
ax.text(pd.Timestamp("2021-01-15"), 108, "Pandemic closure\n(Feb 2020 - Nov 2022)",
        ha="center", va="bottom", fontsize=9, color="#666666", style="italic")

# Recovery boundary
ax.axvline(pd.Timestamp("2023-01-01"), color="#888888", linestyle="--", linewidth=1, alpha=0.7)
ax.text(pd.Timestamp("2023-01-10"), -8, "Border reopened\nJan 2023",
        ha="left", va="bottom", fontsize=8.5, color="#555555")

# Lines
ax.plot(df["date"], df["visitors"], color="#0B7A3B", linewidth=2.4,
        label="Visitor arrivals (index)", zorder=3)
ax.plot(df["date"], df["gaming"], color="#C8891A", linewidth=2.4,
        label="Gross gaming revenue (index)", zorder=3)

# Fill the gap in the recovery phase
mask = df["date"] >= pd.Timestamp("2023-01-01")
ax.fill_between(df.loc[mask, "date"], df.loc[mask, "visitors"], df.loc[mask, "gaming"],
                where=(df.loc[mask, "visitors"] >= df.loc[mask, "gaming"]),
                color="#F2C48A", alpha=0.35, zorder=2,
                label="Gap: visitors back, spending not")

# Annotations
# Trough point (2022-04 approx)
trough = df[(df["date"] >= "2022-03-01") & (df["date"] <= "2022-06-01")].iloc[0]
ax.annotate("Apr 2022:\nvisitors ~13%,\ngaming ~22%\nof 2019",
            xy=(trough["date"], trough["gaming"]),
            xytext=(pd.Timestamp("2018-06-01"), 15),
            fontsize=9, color="#444444",
            arrowprops=dict(arrowstyle="->", color="#666666", lw=0.8))

# Latest point
last = df.iloc[-1]
ax.annotate("Sep 2025:\nvisitors ~100%,\ngaming ~75%",
            xy=(last["date"], last["gaming"]),
            xytext=(pd.Timestamp("2024-02-01"), 45),
            fontsize=9, color="#444444",
            arrowprops=dict(arrowstyle="->", color="#666666", lw=0.8))

# 2019 baseline
ax.axhline(100, color="#BBBBBB", linestyle=":", linewidth=1, zorder=1)
ax.text(pd.Timestamp("2015-02-01"), 102, "2019 monthly average = 100",
        fontsize=8.5, color="#777777")

# Axes
ax.set_ylim(-15, 125)
ax.set_xlim(pd.Timestamp("2014-11-01"), pd.Timestamp("2026-03-01"))
ax.set_ylabel("Index (2019 monthly average = 100)")
ax.set_xlabel("Year")
ax.set_title("Visitors came back. Macau's casinos haven't.",
             loc="left", pad=15)

ax.xaxis.set_major_locator(mdates.YearLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
ax.grid(axis="y", color="#E5E5E5", linewidth=0.7, zorder=0)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# Legend
ax.legend(loc="lower left", frameon=False, ncol=1)

# Source
fig.text(0.01, 0.01,
         "Simulated monthly series for a design exercise; magnitudes approximate DSEC (visitor arrivals) and DICJ (gaming revenue) public data, 2015-2025.",
         fontsize=8, color="#888888", style="italic")

plt.tight_layout(rect=[0, 0.02, 1, 1])
out = r"F:\澳大作业\7204\week7\Practice07\mc65236_visual_practice07.png"
plt.savefig(out, dpi=180, bbox_inches="tight", facecolor="white")
print("saved:", out)
