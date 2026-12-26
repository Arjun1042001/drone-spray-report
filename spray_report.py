"""Drone Spraying Report Tool.
Reads spraying_records.csv and prints a full work report + saves an Excel report
and a chart. Shows: total jobs, acres sprayed, chemical used, total cost,
cost per acre, and summaries by crop, by method and by chemical."""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("spraying_records.csv")
jobs = len(df)
acres = df["Acres"].sum()
chem = df["Qty_L"].sum()
cost = df["Cost_USD"].sum()
cpa = cost / acres

print("=" * 46)
print("        DRONE SPRAYING WORK REPORT")
print("=" * 46)
print(f"Total spraying jobs : {jobs}")
print(f"Total acres sprayed : {acres}")
print(f"Total chemical used : {chem:.1f} litres")
print(f"Total work value    : ${cost:.0f}")
print(f"Cost per acre       : ${cpa:.2f}")
print()
by_crop = df.groupby("Crop").agg(Jobs=("Acres", "size"), Acres=("Acres", "sum"), Cost=("Cost_USD", "sum"))
print("BY CROP:"); print(by_crop.to_string()); print()
by_method = df.groupby("Method").agg(Jobs=("Acres", "size"), Acres=("Acres", "sum"), Cost=("Cost_USD", "sum"))
print("BY METHOD:"); print(by_method.to_string()); print()
by_chem = df.groupby("Chemical").agg(Jobs=("Acres", "size"), Qty_L=("Qty_L", "sum"))
print("BY CHEMICAL:"); print(by_chem.to_string()); print()

summary = pd.DataFrame({"Item": ["Total jobs", "Total acres sprayed", "Total chemical (L)", "Total work value ($)", "Cost per acre ($)"],
                        "Value": [jobs, acres, round(chem, 1), cost, round(cpa, 2)]})
with pd.ExcelWriter("spraying_report.xlsx") as w:
    summary.to_excel(w, sheet_name="Summary", index=False)
    by_crop.to_excel(w, sheet_name="By Crop")
    by_method.to_excel(w, sheet_name="By Method")
    by_chem.to_excel(w, sheet_name="By Chemical")
    df.to_excel(w, sheet_name="All Records", index=False)
print("Excel report saved: spraying_report.xlsx")

by_crop["Acres"].plot(kind="bar", color="#2e7d32", title="Acres sprayed by crop")
plt.ylabel("Acres"); plt.tight_layout(); plt.savefig("chart_acres_by_crop.png")
print("Chart saved: chart_acres_by_crop.png")
