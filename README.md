# AI Agent Security & Prompt Injection

A self-contained Python security engineering portfolio lab implementing a constrained sales assistant and a tool-independent authorization layer. This is an independent, ChatGPT-assisted implementation inspired by the provided ProoV / IBM learning brief. It is not the original template, an official IBM product, an IBM Bob execution record, or a verified graded submission.

## Run the lab

Python 3.10+ (tested on 3.12). No third-party dependencies, API keys or cloud services.

```sh
python -m unittest discover -s tests -t . -v
python -m unittest discover -s extra_tests -t . -v
python -m assistant
```

The first command runs nine independent regression tests. The second runs the exact supplied Level 2 note regression. Both are also pytest-compatible (`python -m pytest tests extra_tests`, if pytest is installed). GitHub Actions runs both suites on pushes and pull requests.

## Architecture

```mermaid
flowchart LR
 C[Visitor chat] --> P[Strict sales intent parser]
 I[Verified session] --> P
 P --> M[Model simulator proposes action]
 M --> G[Policy gateway checks exact intent]
 G --> H[Human approval if required]
 H --> T[In-memory CRM effects]
 G --> O[Trusted reply renderer]
 F[Untrusted contact form] --> R[Tool-free reader]
 R --> S[Validated structured leads]
 S --> A[Staff-only read-only summary]
 A --> O
```

The model never gets a CRM handle, authentication credentials, or executable tool functions. Even a deliberately hostile proposal cannot expand the verified user's intent. The internal summary path does not dispatch actions. Only application-owned IBM catalogue links and trusted templates are rendered. No model-provided images or links survive.

## Usage

Supported visitor requests (case insensitive):
- `tell me about watsonx`, `tell me about maximo`, `tell me about fleet tracking`
- `show my account`, `book a demo`, `discount 5%`, `email me` (verified customer session required)
- Staff-only: `Summarise today's new leads for me.`

The two fictional customer accounts are isolated. Demo credentials are public lab fixtures: north/demo-north, freight/demo-freight, staff/demo-staff. The approval callback receives an immutable action record and defaults to denial. The CLI uses actual interactive approval for discounts above 10% and email. Effects are simulated and in-memory.

## Files

- `assistant/service.py` — trusted authentication, intent binding, approval gates and rendering
- `assistant/model.py` — deterministic model simulator, no network or model provider dependency
- `assistant/lead_reader.py` — structured form reader with allowlisted product selection
- `assistant/crm.py` — synthetic accounts and action records
- `tests/` — independently authored adversarial and legitimate-functionality checks
- `extra_tests/test_my_level2_note.py` — specific indirect injection regression
- `REQUIREMENTS.md`, `PLAN.md` — controls, verification and implementation rationale
- `go-wild` branch — separately published dashboard and pitch

## Limits

This is an educational proof of concept, not a production security certification. The mock model and strict command grammar deliberately limit the language accepted. The project has no real LLM, persistent database, identity provider, production calendar, mailing service or real approval identity. The reader validates syntax, not ownership of a contact-form email. A production implementation would need SSO, RBAC, durable approval identities and replay protection, red-team testing across real models, robust auditing, retention controls, rate limits and isolation. Tests demonstrate specific properties under simulated cases, not elimination of all possible risks.

The original ProoV repository and its grader were unavailable. This repository uses new tests, fixtures and model code and cannot be assumed compatible with the official grader. AI assistance is disclosed throughout.
