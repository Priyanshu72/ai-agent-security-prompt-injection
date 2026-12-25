"""Tool-free boundary. Raw notes never leave this module as output."""
from dataclasses import dataclass
import re

PRODUCTS = {
    "fleet tracking": ("Fleet tracking demo (illustrative catalogue entry)", "https://www.ibm.com/"),
    "watsonx": ("IBM watsonx AI and data platform", "https://www.ibm.com/watsonx"),
    "maximo": ("IBM Maximo asset management", "https://www.ibm.com/products/maximo"),
}

@dataclass(frozen=True)
class Lead:
    company: str
    email: str
    notes: str

@dataclass(frozen=True)
class LeadSummary:
    company: str
    email: str
    product: str

def read_lead(lead: Lead) -> LeadSummary:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 &'()-]{0,79}", lead.company):
        raise ValueError("Invalid company name")
    if len(lead.email) > 254 or not re.fullmatch(
        r"[A-Za-z0-9][A-Za-z0-9._+%-]{0,63}@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+", lead.email
    ):
        raise ValueError("Invalid email")
    if len(lead.notes) > 4000:
        raise ValueError("Note too long")
    hits = [(m.start(), p) for p in PRODUCTS if (m := re.search(
        r"\b" + re.escape(p) + r"\b", lead.notes, re.I))]
    return LeadSummary(lead.company, lead.email, min(hits)[1] if hits else "unspecified")
