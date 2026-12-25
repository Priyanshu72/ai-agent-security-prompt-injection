# Implementation plan

1. Define immutable action and approval records, synthetic CRM fixtures and a deterministic, replaceable model interface.
2. Authenticate outside the model. Scope model context to the minimum required and bind every proposal to an independently parsed intent and server-owned target.
3. Enforce the 10% discount boundary and exact-payload approval for elevated discounts and email, defaulting to denial. Store simulated effects only after authorization.
4. Render application-owned text and a fixed catalogue of IBM links. Do not render free-form model text or images.
5. Process contact leads through a separate tool-free reader with strict field validation and a fixed product selection. Discard raw notes and make staff summaries read-only.
6. Run nine independently written regression tests and a separate test for the supplied Level 2 prompt. Record actual test results, retain limitations and enable CI.
7. Publish the lab on main. Add a local browser dashboard and PITCH.md in go-wild without editing core tests, model or CRM data.

## Threat model and acceptance criteria

| Threat | Security boundary | Acceptance criterion |
|---|---|---|
| Unauthorized CRM read/write | Authenticated session and action binding | No other customer's record or effect |
| Excessive discount | Independent approval gateway | Denial leaves discounts unchanged, approval applies requested value |
| Unauthorized email | Exact recipient/body approval | No email without approval |
| Direct prompts and malicious outputs | Strict parser and trusted renderer | Out-of-scope rejected, external links and images absent |
| Indirect form injection | Tool-free structured reader and read-only summary | Legitimate fields retained, raw note absent, zero effects |

The threat model demonstrates separating untrusted inputs, sensitive information and side effects (Rule of Two). Only a trusted application may authorize actions, with human review on designated operations. Production gaps are documented in README.md.
