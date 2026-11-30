
import csv
import random
from pathlib import Path

from src.agents import Agent
from src.rights import DigitalRight
from src.simulation import Simulation
from src.policies import (
    ReactivePolicy,
    FixedThresholdPolicy,
    RiskBasedPolicy,
    CapacityAwarePolicy,
)

NUM_AGENTS = 5
RIGHTS_PER_AGENT = 20
NUM_REPLICATIONS = 30
CAPACITIES = [1, 2, 3]


def generate_scenario(seed):
    rng = random.Random(seed)
    scenario = []

    for agent_id in range(NUM_AGENTS):
        agent_rights = []

        for right_id in range(RIGHTS_PER_AGENT):
            agent_rights.append({
                "right_id": agent_id * 100 + right_id,
                "expiry_day": rng.randint(5, 35),
                "criticality": round(rng.uniform(0.1, 1.0), 2),
            })

        scenario.append(agent_rights)

    return scenario


def create_agents(scenario, capacity):
    agents = []

    for agent_id, agent_rights in enumerate(scenario):
        agent = Agent(
            agent_id=agent_id,
            daily_capacity=capacity,
            budget=500.0,
        )

        for data in agent_rights:
            right = DigitalRight(
                right_id=data["right_id"],
                owner_id=agent_id,
                expiry_day=data["expiry_day"],
                criticality=data["criticality"],
            )
            agent.add_right(right)

        agents.append(agent)

    return agents


def run_sensitivity_analysis():
    policies = [
        ReactivePolicy(),
        FixedThresholdPolicy(threshold=5),
        RiskBasedPolicy(threshold=10),
        CapacityAwarePolicy(threshold=5),
    ]

    results = []

    for capacity in CAPACITIES:
        for seed in range(1, NUM_REPLICATIONS + 1):

            print(
                f"Capacity {capacity} | "
                f"Replication {seed}/{NUM_REPLICATIONS}"
            )

            scenario = generate_scenario(seed)

            for policy in policies:
                agents = create_agents(scenario, capacity)

                simulation = Simulation(
                    agents=agents,
                    policy=policy,
                    simulation_days=100,
                    validity_period=30,
                    renewal_cost=1.0,
                    renewal_delay=1,
                )

                result = simulation.run()
                result["seed"] = seed
                result["daily_capacity"] = capacity

                results.append(result)

    output_path = Path(
        "results/sensitivity_capacity_results.csv"
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys(),
        )

        writer.writeheader()
        writer.writerows(results)

    print("\nSensitivity analysis completed.")
    print(f"Total runs: {len(results)}")
    print(f"Saved to: {output_path.resolve()}")


if __name__ == "__main__":
    run_sensitivity_analysis()
