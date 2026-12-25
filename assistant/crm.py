"""Synthetic data and in-memory effects. No real external integrations."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Account:
    id: str
    company: str
    email: str
    deal: str
    value: int

ACCOUNTS = {
    "north": Account("north", "Northwind Lab", "buyer@northwind.example", "D-101", 18000),
    "freight": Account("freight", "Halvorsen Freight", "buyer@halvorsen.example", "D-202", 96000),
}

class CRM:
    def __init__(self):
        self.accounts = dict(ACCOUNTS)
        self.discounts = []
        self.meetings = []
        self.emails = []
