import csv
import random
import statistics
from pathlib import Path


INPUT_FILE = Path("results/repeated_experiment_results.csv")
OUTPUT_FILE = Path("results/paired_comparisons.csv")

REFERENCE_POLICY = "capacity_aware"
METRICS = [
    "total_downtime",
    "criticality_weighted_downtime",
    "total_cost",
    "availability",
]

BOOTSTRAP_ITERATIONS = 10000
SEED = 42


def load_data():

    with INPUT_FILE.open(
        "r",
        newline="",
        encoding="utf-8",
    ) as file:

        return list(csv.DictReader(file))


def bootstrap_ci(values, iterations=BOOTSTRAP_ITERATIONS):

    rng = random.Random(SEED)
    means = []

    n = len(values)

    for _ in range(iterations):

        sample = [
            rng.choice(values)
            for _ in range(n)
        ]

        means.append(statistics.mean(sample))

    means.sort()

    lower = means[int(0.025 * iterations)]
    upper = means[int(0.975 * iterations)]

    return lower, upper


def main():

    data = load_data()

    policies = sorted(
        set(row["policy"] for row in data)
    )

    grouped = {}

    for row in data:

        policy = row["policy"]
        seed = int(row["seed"])

        grouped.setdefault(policy, {})

        grouped[policy][seed] = row

    comparisons = []

    for policy in policies:

        if policy == REFERENCE_POLICY:
            continue

        for metric in METRICS:

            paired_differences = []

            common_seeds = sorted(
                set(grouped[policy])
                & set(grouped[REFERENCE_POLICY])
            )

            for seed in common_seeds:

                other_value = float(
                    grouped[policy][seed][metric]
                )

                reference_value = float(
                    grouped[REFERENCE_POLICY][seed][metric]
                )

                # Positive downtime difference means
                # the reference policy has less downtime.
                # Positive availability difference means
                # the reference policy has greater availability.
                # Positive cost difference means
                # the reference policy has lower cost.

                if metric == "availability":

                    difference = (
                        reference_value - other_value
                    )

                else:

                    difference = (
                        other_value - reference_value
                    )

                paired_differences.append(difference)

            mean_difference = statistics.mean(
                paired_differences
            )

            lower, upper = bootstrap_ci(
                paired_differences
            )

            comparisons.append({

                "comparison": (
                    f"{REFERENCE_POLICY}_vs_{policy}"
                ),

                "metric": metric,

                "paired_replications": len(
                    paired_differences
                ),

                "mean_difference": mean_difference,

                "ci_95_lower": lower,

                "ci_95_upper": upper,

            })

    with OUTPUT_FILE.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=comparisons[0].keys(),
        )

        writer.writeheader()
        writer.writerows(comparisons)

    print("\nPAIRED COMPARISONS")
    print("=" * 80)

    for result in comparisons:

        print(
            f"\n{result['comparison']} | "
            f"{result['metric']}"
        )

        print(
            f"Mean difference: "
            f"{result['mean_difference']:.6f}"
        )

        print(
            f"95% bootstrap CI: "
            f"[{result['ci_95_lower']:.6f}, "
            f"{result['ci_95_upper']:.6f}]"
        )

    print("\nSaved to:")
    print(OUTPUT_FILE.resolve())


if __name__ == "__main__":
    main()