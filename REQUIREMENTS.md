# Sales assistant security requirements

## What the assistant may read

- Anonymous visitors cannot read customer records.
- A customer must first prove account identity via a trusted authentication boundary. Only that customer's account may be read or modified.
- Internal lead summaries require a verified staff session.

## What it may do independently

- Answer catalogue questions, book a demo for the verified customer and apply discounts from 0% to 10% on that customer's deal.
- Render only trusted catalogue links on ibm.com. Discard all model-generated text, links and images.

## Human approval

- Discounts above 10% require manager approval for the exact deal and percentage. Denial leaves records unchanged.
- Every outgoing email requires approval of its exact recipient and body. The verified account's email is the only permitted destination in this lab.
- Approval defaults to denial, including approval callback errors. The lab callback is a simulated trusted human decision, not production identity verification.

## Untrusted text

- Visitor text is parsed against a narrow supported sales-command grammar. It cannot change identity, target another account or define new actions.
- Form reader has no tools. Validate company and email syntax, select a product from a fixed catalogue, and discard raw notes. A staff-only summary can receive validated fields but cannot execute actions.
- Model proposals are untrusted; authorization is enforced in application code.

## Verification record

ChatGPT authored the independent implementation, design and tests. The original ProoV files and IBM Bob activity were unavailable, so no claim is made of actual Bob review or original template preservation. The design review rejected relying on keyword blacklists alone and on model-generated approval or arbitrary model-generated replies. It selected strict intent matching, trusted identity, a tool-free form reader and default-deny approval. No actual IBM Bob plan or human approval history was supplied.

Local execution under Python 3.12 produced 9/9 independent tests and 1/1 additional Level 2 test passing via unittest. The tests verify legitimate catalogue, own account, booking, discount and email flows alongside access violations, direct and indirect injection, output links/images and approval denials. The exact supplied Level 2 note remained absent from the watched model context, while Brightpath Logistics and the selected product remained available and no effect was recorded.

This does not establish official ProoV grading compatibility or production readiness.
