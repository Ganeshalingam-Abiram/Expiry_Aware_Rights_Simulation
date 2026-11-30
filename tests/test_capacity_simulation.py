
import unittest

from src.agents import Agent
from src.rights import DigitalRight
from src.simulation import Simulation
from src.policies import ReactivePolicy


class SimulationCapacityTests(unittest.TestCase):

    def test_simulation_respects_daily_renewal_capacity(self):

        agent = Agent(
            agent_id=1,
            daily_capacity=1,
            budget=100.0,
        )

        for right_id in range(3):
            agent.add_right(
                DigitalRight(
                    right_id=right_id,
                    owner_id=1,
                    expiry_day=0,
                    criticality=1.0,
                )
            )

        simulation = Simulation(
            agents=[agent],
            policy=ReactivePolicy(),
            simulation_days=1,
            validity_period=30,
            renewal_cost=1.0,
            renewal_delay=1,
        )

        result = simulation.run()

        # Only one renewal can be initiated on day zero.
        self.assertEqual(result["total_renewals"], 1)

        # The other two rights remain unrenewed.
        self.assertEqual(
            sum(r.renewal_pending for r in agent.rights),
            1,
        )

        self.assertEqual(agent.renewals_today, 1)


if __name__ == "__main__":
    unittest.main()
