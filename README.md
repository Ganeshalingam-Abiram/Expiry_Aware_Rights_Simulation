# Renewal Policies for Expiring Digital Rights: An Agent-Based Simulation

## Overview

This project uses an agent-based simulation to compare renewal policies for expiring digital rights. It evaluates how different renewal strategies affect service availability, downtime, and renewal costs under limited daily processing capacity and budget constraints.

## Research Objective

The objective is to investigate how renewal policies perform under constrained resources. The simulation compares four strategies: Reactive, Fixed Threshold, Risk-Based, and Capacity-Aware policies.

The main evaluation measures are:
- Service availability
- Total downtime
- Criticality-weighted downtime
- Renewal costs

## Experimental Setup

The main experiment uses 30 independent replications with matched random seeds across policies.

- Agents: 5
- Digital rights per agent: 20
- Total digital rights: 100
- Daily renewal capacity: 1 per agent
- Budget: 500 per agent
- Simulation horizon: 100 days
- Renewal processing delay: 1 day
- Renewal validity period: 30 days
- Renewal cost: 1 per right
- Random seeds: 1–30

## Project Structure

- src/: Simulation, agents, rights, and renewal policies
- experiments/: Experiment execution, statistical analysis, and sensitivity analysis
- tests/: Automated unit tests
- results/: Experimental result datasets and summaries
- figures/: Generated charts and visualisations
- reports/: Experimental results and research findings
- docs/: Project documentation

## How to Run

1. Activate the environment: .\.venv\Scripts\Activate.ps1
2. Install dependencies: python -m pip install -r requirements.txt
3. Run experiments: python -m experiments.run_experiment
4. Run statistical analysis: python -m experiments.statistical_analysis
5. Run sensitivity analysis: python -m experiments.sensitivity_analysis
6. Run tests: python -m unittest discover -s tests -v

## Key Findings

Across 30 replications, the Capacity-Aware policy achieved the lowest mean downtime (0.93 days) and highest mean availability (99.99%) under the baseline capacity setting.

The Fixed Threshold policy achieved 31.03 mean downtime days, while the Risk-Based policy achieved 18.27 days. The Reactive policy performed worst, with 373.20 mean downtime days.

Sensitivity experiments showed that increasing daily renewal capacity to 2 or 3 eliminated downtime for all three proactive policies. These findings are specific to the assumptions and configuration of this simulation.

## Limitations

This is a simplified agent-based simulation, not a validated model of a specific real-world digital rights management system.

- Renewal processing delay is fixed at one day.
- Renewal cost and validity period are fixed.
- Initial expiry dates and criticality values are generated synthetically.
- The Capacity-Aware policy uses a heuristic priority score and is not proven optimal.
- Results depend on the selected simulation assumptions and parameters.

## Testing

The project includes nine automated unit tests covering policy behaviour, agent capacity, budget constraints, renewal processing delay, and the digital rights lifecycle.

Run the tests using: python -m unittest discover -s tests -v

## Outputs

Main experiment results:
- results/repeated_experiment_results.csv
- results/policy_summary.csv
- results/paired_comparisons.csv

Sensitivity analysis:
- results/sensitivity_capacity_results.csv
- results/sensitivity_capacity_summary.csv

Figures:
- figures/mean_downtime.png
- figures/mean_availability.png
- figures/mean_cost.png
- figures/capacity_sensitivity_downtime.png

Detailed experimental findings are available in reports/experimental_results.md.
