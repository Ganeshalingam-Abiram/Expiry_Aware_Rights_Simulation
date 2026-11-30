# Experimental Results



## 1. Experimental Objective



This study evaluates different digital-right renewal policies under constrained renewal capacity. The objective is to investigate how proactive renewal strategies affect digital-right availability, downtime, renewal costs, and criticality-weighted downtime.



## 2. Experimental Configuration



| Parameter | Value |

|---|---|

| Number of agents | 5 |

| Rights per agent | 20 |

| Total rights | 100 |

| Simulation horizon | 100 days |

| Renewal validity period | 30 days |

| Renewal cost | 1 unit |

| Renewal processing delay | 1 day |
| Daily renewal capacity | 1 per agent |
| Scenario design | Matched across policies using the same random seeds |

| Initial expiry range | Days 5-35 |

| Criticality range | 0.1-1.0 |

| Main experiment replications | 30 |

| Policies evaluated | 4 |



## 3. Renewal Policies



- Reactive policy

- Fixed-threshold policy

- Risk-based policy

- Capacity-aware policy



## 4. Main Experimental Findings



The initial repeated experiment evaluated four renewal policies across 30 matched scenario replications.



The capacity-aware policy achieved the lowest mean downtime among the evaluated policies under the initial capacity setting of one renewal per agent per day.



The fixed-threshold policy exhibited higher downtime than the capacity-aware policy despite having the same mean renewal cost.



The risk-based policy also achieved comparatively low downtime but incurred higher mean renewal costs than the capacity-aware policy.



The reactive policy resulted in substantially higher downtime, demonstrating the potential disadvantages of waiting until expiration before initiating renewal.



## 5. Paired Bootstrap Analysis



Paired bootstrap comparisons were conducted using 30 matched scenario replications and 10,000 bootstrap resamples.



The comparisons indicated lower downtime for the capacity-aware policy relative to the fixed-threshold, reactive, and risk-based policies in the initial experimental configuration.



The bootstrap confidence intervals for the downtime differences excluded zero in these comparisons.



These findings are exploratory and should not be interpreted as definitive evidence of general superiority.



## 6. Capacity Sensitivity Analysis



A sensitivity experiment evaluated daily renewal capacities of one, two, and three renewals per agent.



Thirty scenario replications were evaluated at each capacity level across all four policies, resulting in 360 simulation runs.



At capacity one, the capacity-aware policy achieved the lowest mean downtime among the proactive policies.



At capacities two and three, the capacity-aware, fixed-threshold, and risk-based policies achieved zero mean downtime in the simulated scenarios.



The reactive policy continued to exhibit substantial downtime at all three capacity levels.



These results suggest that renewal capacity influences the relative performance of renewal strategies and that sufficiently high capacity can reduce the differences between proactive policies in this simulation.



## 7. Limitations



- The simulation represents a simplified digital-right renewal environment.

- Renewal processing delay and lifecycle behaviour are simplified.

- Agent budgets and renewal capacities are modelled using simplified assumptions.

- The capacity-aware policy is a heuristic rather than a mathematically optimal scheduler.

- The experimental scenarios are synthetic.

- Results do not establish performance in real-world digital-right management environments.

- The experiments explore a limited set of parameter configurations.



## 8. Conclusion



The preliminary simulation results suggest that proactive renewal strategies can reduce simulated downtime relative to a reactive renewal strategy.



The capacity-aware heuristic performed favourably in the initial capacity-constrained experimental configuration. However, differences between proactive policies diminished at higher renewal capacities.



Further validation, broader parameter exploration, and careful interpretation are necessary before drawing general conclusions.






## 9. Numerical Results

| Policy | Mean availability | Mean downtime | Weighted downtime | Mean renewal cost |
|---|---:|---:|---:|---:|
| Capacity-Aware | 0.9999 | 0.9333 | 0.3250 | 369.77 |
| Fixed Threshold | 0.9969 | 31.0333 | 6.3667 | 369.77 |
| Risk-Based | 0.9982 | 18.2667 | 3.1597 | 461.40 |
| Reactive | 0.9627 | 373.2000 | 187.8827 | 304.43 |

The capacity-aware policy achieved the lowest mean downtime and criticality-weighted downtime in the baseline experiment. Its mean renewal cost matched the fixed-threshold policy and was lower than the risk-based policy.


## 10. Paired Bootstrap Confidence Intervals

The following table reports paired differences in mean downtime, calculated as comparison policy minus Capacity-Aware policy. Positive values indicate lower downtime for the Capacity-Aware policy.

| Comparison | Mean difference | 95% bootstrap confidence interval |
|---|---:|---:|
| Fixed Threshold | 30.1000 | [23.4333, 37.0000] |
| Reactive | 372.2667 | [366.0333, 378.8000] |
| Risk-Based | 17.3333 | [14.1333, 20.6667] |

The intervals exclude zero in all three comparisons. These exploratory estimates are based on 30 matched scenarios and do not establish general superiority.

