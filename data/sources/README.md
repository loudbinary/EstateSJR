# Beancount sources conventions

This folder contains source-ledger fragments used to build the estate accounting. To keep entries consistent and easy to reconcile, we use the following conventions:

- Spacing: Separate each dated entry with exactly one blank line. Multi-line postings within an entry remain contiguous.
- Reimbursements by Charles Russell:
  - Use a single, amount-less liability posting to represent the claim:
    - `Liabilities:Estate:Beneficiaries:CharlesRussell:NeedsReimbursement`
  - Post the explicit amounts to an income account so the liability is inferred to balance:
    - `Income:Contributions:CharlesRussell <amount> USD`
  - Signs: positive numbers increase income; negative numbers decrease it. If you see odd double-minus amounts (e.g., `--20.00`), normalize to the correct sign.
- Do not attach image/PDF documents via `document` directives in these source files (to avoid missing-files issues). Keep links or notes in separate documentation.

Rationale:

- Using an amount-less liability line lets Beancount infer the balancing amount, keeping entries readable.
- Posting the actual cash outlay to `Income:Contributions:CharlesRussell` standardizes how personal advances are recorded and keeps the growing liability visible.

Auditing tips:

- To list reimbursement entries: search for `NeedsReimbursement`.
- To total contributions: query/postings on `Income:Contributions:CharlesRussell`.
