from src.agents import Agent


class Simulation:
    def __init__(
        self,
        agents,
        policy,
        simulation_days=100,
        validity_period=30,
        renewal_cost=1.0,
        renewal_delay=1,
    ):
        self.agents = agents
        self.policy = policy
        self.simulation_days = simulation_days
        self.validity_period = validity_period
        self.renewal_cost = renewal_cost
        self.renewal_delay = renewal_delay

        self.expired_days = 0
        self.total_renewals = 0
        self.expiry_incidents = 0

    def run(self):

        for current_day in range(self.simulation_days):

            for agent in self.agents:

                # 1. Complete renewals due today.
                for right in agent.rights:
                    if (
                        right.renewal_pending
                        and right.pending_due_day <= current_day
                    ):
                        right.complete_renewal(
                            current_day,
                            self.validity_period,
                        )

                # 2. Reset daily capacity.
                agent.reset_daily_capacity()

                # 3. Calculate renewal priorities.
                candidates = []

                for right in agent.rights:

                    if right.renewal_pending:
                        continue

                    priority = self.policy.priority(
                        right,
                        current_day,
                    )

                    if priority > 0:
                        candidates.append((priority, right))

                # 4. Sort by priority.
                candidates.sort(
                    key=lambda item: item[0],
                    reverse=True,
                )

                # 5. Initiate renewals within capacity and budget.
                for priority, right in candidates:

                    if not agent.can_renew(self.renewal_cost):
                        break

                    right.request_renewal(
                        current_day,
                        delay=self.renewal_delay,
                    )

                    agent.record_renewal(self.renewal_cost)
                    self.total_renewals += 1

                # 6. Measure daily availability.
                for right in agent.rights:

                    if current_day >= right.expiry_day:

                        right.active = False
                        right.expired = True
                        right.downtime += 1

                        self.expired_days += 1

                    else:

                        right.active = True
                        right.expired = False

        return self.get_results()

    def get_results(self):

        all_rights = [
            right
            for agent in self.agents
            for right in agent.rights
        ]

        total_rights = len(all_rights)

        total_downtime = sum(
            right.downtime
            for right in all_rights
        )

        total_cost = sum(
            agent.total_cost
            for agent in self.agents
        )

        expired_rights = sum(
            1
            for right in all_rights
            if right.downtime > 0
        )

        criticality_weighted_downtime = sum(
            right.downtime * right.criticality
            for right in all_rights
        )

        availability = (
            1 - total_downtime / (total_rights * self.simulation_days)
            if total_rights > 0 and self.simulation_days > 0
            else 0
        )

        return {
            "policy": self.policy.name,
            "simulation_days": self.simulation_days,
            "total_rights": total_rights,
            "total_renewals": self.total_renewals,
            "expired_rights": expired_rights,
            "total_expired_days": self.expired_days,
            "total_downtime": total_downtime,
            "availability": availability,
            "criticality_weighted_downtime": (
                criticality_weighted_downtime
            ),
            "total_cost": total_cost,
        }