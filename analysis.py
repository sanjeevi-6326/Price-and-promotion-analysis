"""How do discount level and display affect units sold and revenue?"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

df = pd.read_csv("grocery.csv")
assert df.isna().sum().sum() == 0, "missing values"
df["disc"] = df.Discount.str.rstrip("%").astype(float) / 100
# Assumption: same list price everywhere, taken as 100. The data has no selling price.
df["revenue_index"] = df.Sales * 100 * (1 - df.disc)

summary = df.groupby("disc")[["Sales", "revenue_index"]].mean()
print(summary.round(1).to_string())
print(df.groupby("Display").Sales.mean().round(1).to_string())
for col in ("Discount", "Display"):
    groups = [g.Sales.values for _, g in df.groupby(col)]
    print(f"ANOVA units by {col}: p = {stats.f_oneway(*groups).pvalue:.3f}")

fig, ax = plt.subplots(1, 2, figsize=(10, 4))
labels = [f"{d:.0%}" for d in summary.index]
for a, col, title in [(ax[0], "Sales", "Average units per store-week"),
                      (ax[1], "revenue_index", "Average revenue index")]:
    a.bar(labels, summary[col])
    a.set_title(title)
    a.set_xlabel("Discount")
plt.tight_layout()
plt.savefig("results.png", dpi=150)
