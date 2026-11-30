import csv
from pathlib import Path

import matplotlib.pyplot as plt


INPUT_FILE = Path("results/policy_summary.csv")
FIGURES_DIR = Path("figures")

FIGURES_DIR.mkdir(parents=True, exist_ok=True)


def load_summary():

    with INPUT_FILE.open(
        "r",
        newline="",
        encoding="utf-8",
    ) as file:

        return list(csv.DictReader(file))


def plot_metric(data, metric, std_metric, title, ylabel, filename):

    policies = [row["policy"] for row in data]

    means = [
        float(row[metric])
        for row in data
    ]

    errors = [
        float(row[std_metric])
        for row in data
    ]

    plt.figure(figsize=(10, 6))

    plt.bar(
        policies,
        means,
        yerr=errors,
        capsize=5,
    )

    plt.title(title)
    plt.ylabel(ylabel)
    plt.xlabel("Renewal policy")
    plt.xticks(rotation=20)
    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / filename,
        dpi=300,
    )

    plt.close()


def main():

    data = load_summary()

    plot_metric(
        data,
        "total_downtime_mean",
        "total_downtime_std",
        "Mean Total Downtime by Policy",
        "Total downtime (right-days)",
        "mean_downtime.png",
    )

    plot_metric(
        data,
        "availability_mean",
        "availability_std",
        "Mean Availability by Policy",
        "Availability",
        "mean_availability.png",
    )

    plot_metric(
        data,
        "total_cost_mean",
        "total_cost_std",
        "Mean Renewal Cost by Policy",
        "Renewal cost",
        "mean_cost.png",
    )

    print("Three figures generated successfully.")

    for filename in [
        "mean_downtime.png",
        "mean_availability.png",
        "mean_cost.png",
    ]:

        print(
            FIGURES_DIR / filename
        )


if __name__ == "__main__":
    main()