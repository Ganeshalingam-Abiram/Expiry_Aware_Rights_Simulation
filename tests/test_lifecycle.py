
import unittest

from src.agents import Agent
from src.rights import DigitalRight
from src.simulation import Simulation
from src.policies import ReactivePolicy


class LifecycleTests(unittest.TestCase):

    def test_expiry_and_renewal_reactivation(self):

        agent = Agent(
            agent_id=1,
            daily_capacity=1,
            budget=10.0,
        )

        right = DigitalRight(
            right_id=1,
            owner_id=1,
            expiry_day=1,
            criticality=1.0,
        )

        agent.add_right(right)

        simulation = Simulation(
            agents=[agent],
            policy=ReactivePolicy(),
            simulation_days=3,
            validity_period=30,
            renewal_cost=1.0,
            renewal_delay=1,
        )

        result = simulation.run()

        # The right should have experienced one day of downtime.
        self.assertEqual(right.downtime, 1)

        # One renewal should have been completed.
        self.assertEqual(right.renewal_count, 1)

        # The right should be active again after renewal.
        self.assertTrue(right.active)
        self.assertFalse(right.expired)
        self.assertFalse(right.renewal_pending)

        # The simulation should report one day of downtime.
        self.assertEqual(result["total_downtime"], 1)


if __name__ == "__main__":
    unittest.main()
