import csv
import statistics
from pathlib import Path


INPUT_FILE = Path("results/repeated_experiment_results.csv")
OUTPUT_FILE = Path("results/policy_summary.csv")

METRICS = [
    "availability",
    "total_downtime",
    "criticality_weighted_downtime",
    "total_renewals",
    "total_cost",
    "expired_rights",
]


def load_results():

    with INPUT_FILE.open(
        "r",
        newline="",
        encoding="utf-8",
    ) as file:

        return list(csv.DictReader(file))


def analyse():

    data = load_results()

    policies = sorted(
        set(row["policy"] for row in data)
    )

    summary = []

    for policy in policies:

        policy_data = [
            row for row in data
            if row["policy"] == policy
        ]

        result = {
            "policy": policy,
            "replications": len(policy_data),
        }

        for metric in METRICS:

            values = [
                float(row[metric])
                for row in policy_data
            ]

            result[f"{metric}_mean"] = (
                statistics.mean(values)
            )

            result[f"{metric}_std"] = (
                statistics.stdev(values)
                if len(values) > 1
                else 0.0
            )

            result[f"{metric}_min"] = min(values)
            result[f"{metric}_max"] = max(values)

        summary.append(result)

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with OUTPUT_FILE.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=summary[0].keys(),
        )

        writer.writeheader()
        writer.writerows(summary)

    print("\nPOLICY SUMMARY")
    print("=" * 80)

    for result in summary:

        print(f"\nPolicy: {result['policy']}")

        for metric in METRICS:

            mean = result[f"{metric}_mean"]
            std = result[f"{metric}_std"]

            print(
                f"{metric}: "
                f"mean={mean:.4f}, "
                f"std={std:.4f}"
            )

    print("\nSummary saved to:")
    print(OUTPUT_FILE.resolve())


if __name__ == "__main__":
    analyse()