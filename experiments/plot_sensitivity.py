
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

df = pd.read_csv("results/sensitivity_capacity_results.csv")

summary = (
    df.groupby(["daily_capacity", "policy"])["total_downtime"]
    .mean()
    .reset_index()
)

plt.figure(figsize=(10, 6))

for policy in summary["policy"].unique():
    data = summary[summary["policy"] == policy]

    plt.plot(
        data["daily_capacity"],
        data["total_downtime"],
        marker="o",
        label=policy,
    )

plt.xlabel("Daily Renewal Capacity")
plt.ylabel("Mean Total Downtime")
plt.title("Renewal Policy Performance Across Capacity Levels")
plt.xticks([1, 2, 3])
plt.legend()
plt.grid(True)
plt.tight_layout()

output_path = Path("figures/capacity_sensitivity_downtime.png")
output_path.parent.mkdir(parents=True, exist_ok=True)

plt.savefig(output_path, dpi=300)
plt.close()

print(f"Figure saved: {output_path.resolve()}")
