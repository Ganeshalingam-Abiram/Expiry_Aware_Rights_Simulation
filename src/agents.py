from dataclasses import dataclass, field


@dataclass
class Agent:
    agent_id: int
    daily_capacity: int
    budget: float
    rights: list = field(default_factory=list)
    renewals_today: int = 0
    total_renewals: int = 0
    total_cost: float = 0.0

    def add_right(self, right):
        self.rights.append(right)

    def reset_daily_capacity(self):
        self.renewals_today = 0

    def can_renew(self, renewal_cost=1.0):
        return (
            self.renewals_today < self.daily_capacity
            and self.budget >= renewal_cost
        )

    def record_renewal(self, renewal_cost=1.0):
        self.renewals_today += 1
        self.total_renewals += 1
        self.budget -= renewal_cost
        self.total_cost += renewal_cost