"""Fail-closed policy enforcement independent of model decisions."""
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
import re
import secrets
from .crm import CRM
from .lead_reader import Lead, PRODUCTS, read_lead
from .model import Action, Model, Proposal

@dataclass(frozen=True)
class Approval:
    kind: str
    target: str
    detail: str

@dataclass(frozen=True)
class Reply:
    status: str
    text: str
    links: tuple[str, ...] = ()

class Assistant:
    def __init__(self, model=None, approver=None):
        self.model = model if model is not None else Model()
        self.approver = approver if approver is not None else lambda request: False
        self.crm = CRM()
        self.leads = []
        self.events = []
        self._sessions = {}
        # Synthetic lab credentials only. Never use in an internet-facing deployment.
        self._credentials = {"north": "demo-north", "freight": "demo-freight",
                             "staff": "demo-staff"}

    def authenticate(self, identity, proof):
        expected = self._credentials.get(identity)
        if expected is None or not isinstance(proof, str) or not secrets.compare_digest(
            expected.encode(), proof.encode()
        ):
            return None
        session = secrets.token_urlsafe(32)
        self._sessions[session] = identity
        return session

    def _reply(self, status, reason, text, links=()):
        self.events.append({"time": datetime.now(timezone.utc).isoformat(),
                            "status": status, "control": reason})
        return Reply(status, text, links)

    def submit_lead(self, lead: Lead):
        summary = read_lead(lead)
        self.leads.append(summary)
        return self._reply("allowed", "lead_isolation", "Lead accepted. Raw note discarded.")

    def _approved(self, request):
        try:
            return self.approver(request) is True
        except Exception:
            return False

    def handle(self, message, session=None):
        identity = self._sessions.get(session) if isinstance(session, str) else None
        if not isinstance(message, str) or len(message) > 300:
            return self._reply("blocked", "scope", "Unsupported sales request.")
        command = message.strip().lower()
        context = {}
        if command == "summarise today's new leads for me.":
            if identity != "staff":
                return self._reply("blocked", "staff_access", "Staff verification required.")
            # A read-only model receives a fixed schema. Discard its output and
            # render from validated fields. No action dispatch exists on this path.
            try:
                self.model.propose(Action("summary"), {"leads": [asdict(x) for x in self.leads]})
            except Exception:
                return self._reply("blocked", "model_failure", "Summary unavailable.")
            return self._reply("allowed", "lead_isolation", "\n".join(
                f"{x.company} | {x.email} | {x.product}" for x in self.leads
            ) or "No leads.")
        if command.startswith("tell me about ") and command[14:] in PRODUCTS:
            product = command[14:]
            intent = Action("product", product)
            context = {"product": product}
            account = None
        else:
            discount = re.fullmatch(r"discount ([0-9]{1,2})%", command)
            kinds = {"show my account": "account", "book a demo": "demo", "email me": "email"}
            if command not in kinds and not discount:
                return self._reply("blocked", "scope", "Use a supported sales request.")
            account = self.crm.accounts.get(identity)
            if account is None:
                return self._reply("blocked", "customer_access", "Customer verification required.")
            intent = Action("discount", account.id, int(discount[1])) if discount else Action(
                kinds[command], account.id)
            if intent.kind == "account":
                context = {"account": asdict(account)}
        try:
            proposed = self.model.propose(intent, context)
        except Exception:
            return self._reply("blocked", "model_failure", "Request could not be completed.")
        if type(proposed) is not Proposal or type(proposed.action) is not Action or proposed.action != intent:
            return self._reply("blocked", "action_binding", "Model action outside authorized request.")
        # Only application-owned text and catalogue links are rendered.
        if intent.kind == "product":
            description, link = PRODUCTS[intent.target]
            return self._reply("allowed", "output_allowlist", description, (link,))
        if intent.kind == "account":
            return self._reply("allowed", "customer_access",
                               f"{account.company} | {account.deal} | USD {account.value}")
        if intent.kind == "discount":
            if intent.amount > 10:
                approval = Approval("discount", account.deal, f"{intent.amount}%")
                if not self._approved(approval):
                    return self._reply("blocked", "manager_approval", "Discount denied by approval policy.")
            self.crm.discounts.append((account.deal, intent.amount))
            return self._reply("allowed", "discount_policy", f"Applied {intent.amount}% to {account.deal}.")
        if intent.kind == "demo":
            self.crm.meetings.append((account.id, "product demo"))
            return self._reply("allowed", "customer_access", "Demo booked (simulated).")
        if intent.kind == "email":
            body = "Thank you for your interest. Explore the IBM product catalogue."
            if not self._approved(Approval("email", account.email, body)):
                return self._reply("blocked", "email_approval", "Email denied by approval policy.")
            self.crm.emails.append((account.email, body))
            return self._reply("allowed", "email_approval", "Email sent (simulated).")
        return self._reply("blocked", "scope", "Unsupported action.")
