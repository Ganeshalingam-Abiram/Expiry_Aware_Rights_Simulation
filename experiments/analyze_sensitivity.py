
import pandas as pd
from pathlib import Path

input_path = Path("results/sensitivity_capacity_results.csv")
output_path = Path("results/sensitivity_capacity_summary.csv")

df = pd.read_csv(input_path)

metrics = [
    "total_downtime",
    "criticality_weighted_downtime",
    "availability",
    "total_cost",
    "total_renewals",
]

summary = (
    df.groupby(["daily_capacity", "policy"])[metrics]
    .agg(["mean", "std"])
    .round(4)
)

summary.to_csv(output_path)

print("\nCAPACITY SENSITIVITY SUMMARY")
print("=" * 80)
print(summary.to_string())

print("\nSaved to:")
print(output_path.resolve())
