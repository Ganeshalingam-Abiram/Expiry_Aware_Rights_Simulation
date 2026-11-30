from dataclasses import dataclass


@dataclass
class DigitalRight:
    right_id: int
    owner_id: int
    expiry_day: int
    criticality: float
    active: bool = True
    renewal_count: int = 0
    expired: bool = False
    downtime: int = 0
    renewal_pending: bool = False
    pending_due_day: int = -1

    def days_remaining(self, current_day: int) -> int:
        return self.expiry_day - current_day

    def request_renewal(self, current_day: int, delay: int = 1):
        if not self.renewal_pending:
            self.renewal_pending = True
            self.pending_due_day = current_day + delay

    def complete_renewal(self, current_day: int, validity_period: int):
        self.expiry_day = current_day + validity_period
        self.active = True
        self.expired = False
        self.renewal_pending = False
        self.pending_due_day = -1
        self.renewal_count += 1