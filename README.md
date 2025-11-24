# SJR Estate Ledger Conventions

## Rental Income Namespace Consolidation

Charles Russell rental receipts formerly posted to:
`Income:Estate:Inventory:RealEstate:VA:Warehouse:Rent`

This path mixed beneficiary-specific income with general estate inventory and Virginia warehouse real‑estate classification, obscuring beneficiary rent flows.

All Charles Russell rental income postings have been migrated to:
`Income:Estate:CharlesRussell:RentalIncome:Warehouse`

An open directive was added (dated 2016-06-21) immediately before the first historical deposit using the new account:
`2016-06-21 open Income:Estate:CharlesRussell:RentalIncome:Warehouse USD`

## Townhouses Sub-Namespace Introduction

Non-Sam Segar cash / branch / ATM rental deposits made directly by Charles Russell are being segregated into a dedicated sub-account:
`Income:Estate:CharlesRussell:RentalIncome:Townhouses`

Open directive placed at the first chronological deposit date:
`2012-11-08 open Income:Estate:CharlesRussell:RentalIncome:Townhouses USD`

### Purpose

- Distinguishes direct cash/ATM/branch townhouse rental proceeds from structured ACH rental receipts (Sam Segar) posted to `...:RentalIncome:Warehouse`.
- Enables forensic comparison: Warehouse (ACH) vs Townhouses (manual deposits) for timing, completeness, and potential discrepancies.
- Reduces ambiguity of the former generic `Income:Cash` postings, improving clarity of source and beneficiary linkage.

### Migration Status

- ATM cash deposit transactions (initial batch) have been reclassified from `Income:Cash` to the Townhouses account.
- Remaining non-ACH deposit lines still show `Income:Cash` pending validation of their exact property sources before bulk conversion.
- After validation, convert the rest of qualifying deposit postings and remove residual `Income:Cash` usages tied to Charles Russell rental inflows.

### Query Ideas

You can compare streams with Beancount queries:

```beancount
SELECT account, SUM(position) WHERE account ~ 'Income:Estate:CharlesRussell:RentalIncome:(Warehouse|Townhouses)' GROUP BY account;
```

Add time filters for monthly or quarterly aggregation to spot gaps in Townhouses deposits vs expected rent schedule.

## Rationale

- Separates beneficiary-linked rental inflows from generic inventory categories.
- Aligns with Timothy West rental consolidation (`Income:Estate:TimothyWest:RentalIncome:Warehouse`).
- Enables clear forensic aggregation of Charles Russell self-directed rental income vs. other estate inflows.
- Reduces path length complexity and risk of misclassification.

## Forensic Tagging (Reminder)

Use hash tags on transactions (e.g. `#PROBLEMATIC`, `#PERSONAL_USE`, `#SELF_DEALING`) for rapid filtered reporting. Legitimate labor by Timothy A./Alan West is excluded from problematic tallies.

## Reimbursement Pattern

Each reimbursement: credit contribution income account (e.g. `Income:Contributions:CharlesRussell`) and offset liability (`Liabilities:Estate:Beneficiaries:CharlesRussell:Reimbursements`). Keep amounts synchronized; do not net with expenses directly.

## Spacing & Attachments

- One blank line between transactions for readability.
- External document/image directives (.png/.jpg/.pdf) are commented out to maintain portability of the ledger.

## Next Steps (Optional)

- Migrate any remaining beneficiary-specific income accounts to their own `Income:Estate:<Beneficiary>:RentalIncome:Warehouse` paths.
- Complete Townhouses migration for all qualifying non-ACH deposit lines after property source confirmation.
- Add automated Beancount queries for monthly beneficiary rental totals.
- Integrate property tax reconciliation entries referencing appropriate jurisdictional tax accounts.

