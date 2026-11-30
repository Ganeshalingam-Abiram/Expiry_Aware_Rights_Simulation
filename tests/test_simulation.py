import unittest

from src.agents import Agent
from src.rights import DigitalRight
from src.policies import (
    ReactivePolicy,
    FixedThresholdPolicy,
    RiskBasedPolicy,
    CapacityAwarePolicy,
)


class PolicyTests(unittest.TestCase):

    def setUp(self):
        self.right = DigitalRight(
            right_id=1,
            owner_id=1,
            expiry_day=10,
            criticality=0.9,
        )

    def test_reactive_policy_waits_until_expiry(self):
        policy = ReactivePolicy()

        self.assertEqual(policy.priority(self.right, 9), 0)
        self.assertGreater(policy.priority(self.right, 10), 0)

    def test_fixed_threshold_policy(self):
        policy = FixedThresholdPolicy(threshold=5)

        self.assertEqual(policy.priority(self.right, 4), 0)
        self.assertGreater(policy.priority(self.right, 5), 0)

    def test_risk_based_policy(self):
        policy = RiskBasedPolicy(threshold=5)

        self.assertEqual(policy.priority(self.right, 0), 0)
        self.assertGreater(policy.priority(self.right, 6), 0)

    def test_capacity_aware_policy_threshold(self):
        policy = CapacityAwarePolicy(threshold=5)

        self.assertEqual(policy.priority(self.right, 4), 0)
        self.assertGreater(policy.priority(self.right, 5), 0)

    def test_agent_capacity(self):
        agent = Agent(agent_id=1, daily_capacity=2, budget=10)

        self.assertTrue(agent.can_renew())
        agent.record_renewal()

        self.assertTrue(agent.can_renew())
        agent.record_renewal()

        self.assertFalse(agent.can_renew())

    def test_renewal_request_delay(self):
        right = self.right

        right.request_renewal(current_day=5, delay=2)

        self.assertTrue(right.renewal_pending)
        self.assertEqual(right.pending_due_day, 7)


if __name__ == "__main__":
    unittest.main()