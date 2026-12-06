"""Exploratory charts (prototypes for me, not for the final PDF).
Input : transformations/ears_net_tidy.csv
Output: charts/exploratory/*.png
Tool  : Python 3 + pandas + matplotlib.  Run from the repository root.
"""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("transformations/ears_net_tidy.csv")
df = df[~df["not_eu_eea"]]                        # EU/EEA only (UK and Liechtenstein out)
ORDER = ["E. coli - 3rd-gen. cephalosporins", "K. pneumoniae - carbapenems",
         "K. pneumoniae - 3rd-gen. cephalosporins", "S. aureus - meticillin (MRSA)"]
HL, GREY, INK, INK2 = "#257de0", "#c4c4c4", "#191919", "#666666"
SRC = "Source: ECDC, Surveillance Atlas of Infectious Diseases (EARS-Net), data 2016-2025, extracted 6 Dec 2026."
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": INK2, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2})

# 1 · Q2: trend 2016-2025, one line per country, Italy highlighted
fig, axes = plt.subplots(2, 2, figsize=(10, 7), sharex=True)
for ax, bd in zip(axes.flat, ORDER):
    d = df[(df.bug_drug == bd) & (~df.low_n)]
    for c, g in d.groupby("country_code"):
        if c == "IT":
            continue
        ax.plot(g.year, g.pct_resistant, color=GREY, lw=1)
    it = d[d.country_code == "IT"]
    ax.plot(it.year, it.pct_resistant, color=HL, lw=2, marker="o", ms=3)
    ax.annotate("Italy", (it.year.iloc[-1], it.pct_resistant.iloc[-1]), xytext=(4, 0),
                textcoords="offset points", color=INK, va="center")
    ax.set_title(bd, loc="left", color=INK)
    ax.set_ylim(0, 100); ax.set_ylabel("% resistant isolates"); ax.grid(axis="y", color="#eeeeee")
fig.suptitle("Q2 · Resistance 2016-2025 in EU/EEA countries (grey) and Italy (blue)", x=0.01, ha="left", color=INK)
fig.text(0.01, 0.005, SRC + " Points with fewer than 30 tested isolates removed.", color=INK2, fontsize=7)
fig.tight_layout(rect=(0, 0.02, 1, 1)); fig.savefig("charts/exploratory/q2-trends-2016-2025.png", dpi=150)

# 2 · Q2: slope chart 2016 vs 2025, K. pneumoniae resistant to carbapenems
bd = "K. pneumoniae - carbapenems"
d = df[(df.bug_drug == bd) & df.year.isin([2016, 2025]) & (~df.low_n)]
w = d.pivot(index="country", columns="year", values="pct_resistant").dropna()
w["change"] = w[2025] - w[2016]
fig, ax = plt.subplots(figsize=(6, 7))
labels = []
for country, r in w.iterrows():
    big = abs(r.change) >= 10 or country == "Italy"
    col = HL if country == "Italy" else (INK2 if big else GREY)
    ax.plot([0, 1], [r[2016], r[2025]], color=col, lw=2 if big else 1, marker="o", ms=3)
    if big:
        labels.append([r[2025], f"{country} {r[2016]:.0f}% → {r[2025]:.0f}%"])
labels.sort()                                     # push labels apart so they do not overlap
for i in range(1, len(labels)):
    labels[i][0] = max(labels[i][0], labels[i - 1][0] + 2.5)
for y, text in labels:
    ax.annotate(text, (1.04, y), va="center", fontsize=8, color=HL if text.startswith("Italy") else INK)
ax.set_xticks([0, 1], ["2016", "2025"]); ax.set_xlim(-0.1, 1.9); ax.set_ylim(0, 80)
ax.set_ylabel("% resistant isolates"); ax.spines["bottom"].set_visible(False)
ax.set_title("Q2 · K. pneumoniae resistant to carbapenems, 2016 vs 2025\n(labelled: change of 10 points or more, and Italy)", loc="left", color=INK)
fig.text(0.01, 0.005, SRC, color=INK2, fontsize=6)
fig.tight_layout(rect=(0, 0.02, 1, 1)); fig.savefig("charts/exploratory/q2-slope-kpneumoniae-carbapenems.png", dpi=150)

# 3 · Q3: Italy vs the other countries in 2025, with 95% confidence intervals
fig, axes = plt.subplots(1, 4, figsize=(13, 7))
for ax, bd in zip(axes, ORDER):
    d = df[(df.bug_drug == bd) & (df.year == 2025) & (~df.low_n)].sort_values("pct_resistant")
    y = range(len(d))
    cols = [HL if c == "IT" else INK2 for c in d.country_code]
    ax.hlines(list(y), d.ci95_low, d.ci95_high, color=cols, lw=1)
    ax.scatter(d.pct_resistant, list(y), color=cols, s=18, zorder=3)
    ax.set_yticks(list(y), d.country, fontsize=7)
    for t, c in zip(ax.get_yticklabels(), d.country_code):
        if c == "IT":
            t.set_color(HL); t.set_fontweight("bold")
    ax.set_xlim(0, 100); ax.set_xlabel("% resistant isolates (95% CI)")
    ax.set_title(bd.replace(" - ", "\n"), loc="left", color=INK, fontsize=9); ax.grid(axis="x", color="#eeeeee")
fig.suptitle("Q3 · Where Italy stands in 2025 (blue), EU/EEA countries sorted by % resistant", x=0.01, ha="left", color=INK)
fig.text(0.01, 0.005, SRC + " 95% CI: Wilson score interval, computed by me.", color=INK2, fontsize=7)
fig.tight_layout(rect=(0, 0.02, 1, 1)); fig.savefig("charts/exploratory/q3-italy-2025.png", dpi=150)
print("ok")

# 4 · Q1: consumption vs resistance, 2025, one dot per country
q1 = pd.read_csv("transformations/q1_consumption_resistance_2025.csv")
fig, axes = plt.subplots(2, 2, figsize=(10, 8))
for ax, bd in zip(axes.flat, ORDER):
    d = q1.dropna(subset=[bd])
    rho = d["consumption_ddd"].rank().corr(d[bd].rank())
    ax.scatter(d.consumption_ddd, d[bd], s=22, color=INK2, zorder=3)
    it = d[d.country == "Italy"]
    ax.scatter(it.consumption_ddd, it[bd], s=40, color=HL, zorder=4)
    for _, r in d.iterrows():
        ax.annotate(r.country, (r.consumption_ddd, r[bd]), xytext=(3, 2), textcoords="offset points",
                    fontsize=6.5, color=HL if r.country == "Italy" else INK2)
    ax.set_title(f"{bd}  (Spearman ρ = {rho:.2f}, {len(d)} countries)", loc="left", color=INK, fontsize=9)
    ax.set_xlim(5, 35); ax.set_ylim(0, 100); ax.grid(color="#eeeeee")
    ax.set_xlabel("Antibiotic consumption, J01, DDD per 1 000 inhabitants per day")
    ax.set_ylabel("% resistant isolates")
fig.suptitle("Q1 · Antibiotic consumption and resistance in EU/EEA countries, 2025 (Italy in blue)", x=0.01, ha="left", color=INK)
fig.text(0.01, 0.005, "Sources: ECDC, ESAC-Net (AMC dashboard, total care sector) and EARS-Net (Surveillance Atlas), 2025. "
         "Sweden has no consumption data for 2025. Correlation is not causation.", color=INK2, fontsize=7)
fig.tight_layout(rect=(0, 0.02, 1, 1)); fig.savefig("charts/exploratory/q1-consumption-vs-resistance-2025.png", dpi=150)
print("q1 ok")
