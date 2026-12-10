"""Step 3 of the LA Times content analysis: summarize the hand-coded articles.

Usage:  python analyze_coding.py latimes_targeted_coded.csv
Prints counts by period and saves a versioned figure; nothing is overwritten.
"""
import sys, pandas as pd, matplotlib.pyplot as plt

df = pd.read_csv(sys.argv[1], dtype={"doc_id": str})
df["year"] = pd.to_datetime(df["date"]).dt.year
unique = df[df["duplicate_of"].isna()]
print(f"articles: {len(df)} | unique after removing duplicates: {len(unique)}")
for col in ["about_immigration", "cost_frame", "births_children_cost", "mexican_women", "sterilization"]:
    print(f"{col}: {int(unique[col].sum())} of {len(unique)}")
print("\nstance among cost-framed articles:\n", unique.loc[unique.cost_frame == 1, "stance"].value_counts())

bins = {"1965-70": (1965, 1970), "1971-74": (1971, 1974), "1975-79": (1975, 1979)}
for name, (a, b) in bins.items():
    s = unique[(unique.year >= a) & (unique.year <= b)]
    print(f"{name}: {len(s)} unique | cost_frame {int(s.cost_frame.sum())} | births/children as cost {int(s.births_children_cost.sum())}")

by_year = unique.groupby("year")[["cost_frame", "births_children_cost"]].sum().reindex(range(1965, 1980), fill_value=0)
fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(by_year.index - 0.2, by_year.cost_frame, width=0.4, color="0.7", label="Immigrant use of public money framed as a cost")
ax.bar(by_year.index + 0.2, by_year.births_children_cost, width=0.4, color="#2a6fdb", label="Births or children framed as a cost")
ax.axvspan(1970.5, 1974.5, color="0.93", zorder=0)
ax.text(1972.5, ax.get_ylim()[1]*0.97 if False else 9.3, "Sterilizations at LAC-USC\n(1971-74)", ha="center", va="top", fontsize=9, color="0.35")
ax.set_ylabel("Articles (hand-coded, duplicates removed)")
ax.set_xticks(by_year.index); ax.tick_params(axis="x", rotation=45)
ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(0, 0.85)); ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout(); plt.savefig("figure2_coded_v2026-12-10.png", dpi=200)
