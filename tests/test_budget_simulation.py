
import unittest

from src.agents import Agent
from src.rights import DigitalRight
from src.simulation import Simulation
from src.policies import ReactivePolicy


class SimulationBudgetTests(unittest.TestCase):

    def test_simulation_respects_agent_budget(self):

        agent = Agent(
            agent_id=1,
            daily_capacity=1,
            budget=0.5,
        )

        right = DigitalRight(
            right_id=1,
            owner_id=1,
            expiry_day=0,
            criticality=1.0,
        )

        agent.add_right(right)

        simulation = Simulation(
            agents=[agent],
            policy=ReactivePolicy(),
            simulation_days=1,
            validity_period=30,
            renewal_cost=1.0,
            renewal_delay=1,
        )

        result = simulation.run()

        self.assertEqual(result["total_renewals"], 0)
        self.assertEqual(agent.total_cost, 0.0)
        self.assertFalse(right.renewal_pending)
        self.assertEqual(right.downtime, 1)


if __name__ == "__main__":
    unittest.main()
