# Agent Security Lab — control validation dashboard

**Audience:** Security engineering teams evaluating assistant integrations, GRC teams reviewing approval workflows, and developers learning secure agent architecture.

**Value:** Demonstrate policy behavior and collect repeatable evidence before connecting AI agents to sensitive systems. The prototype shows eight scenarios and makes blocked requests, approvals and simulated effects observable. It is a learning tool, not a priced production product.

## Two-minute interview demonstration

1. Run `python -m dashboard.server` and open http://127.0.0.1:8765.
2. Select the Brightpath indirect injection scenario. Run it and inspect the watched model context: the company, email and selected product remain while the raw instruction is absent. The summary succeeds without sending email or changing a deal.
3. Select cross-account access. The model proposes a different account, and the action-binding policy blocks it.
4. Choose the 25% discount scenario with Deny. Confirm zero discount effects, then rerun with Approve and observe the exact deal and percentage in the approval record and one simulated discount.
5. Select the malicious output scenario and inspect the trusted IBM catalogue link.
6. Show the GitHub Actions workflow and the nine independent tests plus Level 2 test.

**Next upgrade:** Real identity-provider integration in an isolated sandbox, durable approval records with expiry and replay defense, and controlled evaluations against a real LLM. These would require separate authorization and additional security review.

This dashboard is AI-assisted and independently built from the supplied learning brief. It uses the same Python security policy as main, public synthetic credentials, fresh state every run, a deterministic model simulator and no real integrations.
