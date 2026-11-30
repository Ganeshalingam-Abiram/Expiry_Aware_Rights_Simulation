class RenewalPolicy:
    name = "base"

    def priority(self, right, current_day):
        raise NotImplementedError


class ReactivePolicy(RenewalPolicy):
    name = "reactive"

    def priority(self, right, current_day):
        if right.days_remaining(current_day) <= 0:
            return 100 + right.criticality

        return 0


class FixedThresholdPolicy(RenewalPolicy):
    name = "fixed_threshold"

    def __init__(self, threshold=5):
        self.threshold = threshold

    def priority(self, right, current_day):
        remaining = right.days_remaining(current_day)

        if remaining <= self.threshold:
            return 100 + right.criticality

        return 0


class RiskBasedPolicy(RenewalPolicy):
    name = "risk_based"

    def __init__(self, threshold=10):
        self.threshold = threshold

    def priority(self, right, current_day):
        remaining = right.days_remaining(current_day)

        if remaining <= self.threshold:
            urgency = max(0, self.threshold - remaining)
            return right.criticality * (10 + urgency)

        return 0


class CapacityAwarePolicy(RenewalPolicy):
    name = "capacity_aware"

    def __init__(self, threshold=10):
        self.threshold = threshold

    def priority(self, right, current_day):
        remaining = right.days_remaining(current_day)

        if remaining <= self.threshold:
            urgency = max(0, self.threshold - remaining)

            # Prioritise urgency, then criticality.
            return urgency * 10 + right.criticality

        return 0