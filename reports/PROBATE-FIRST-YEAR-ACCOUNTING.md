# Schedule A – Initial Inventory (CC-1670)

- Purpose: Detailed schedule supporting Virginia Form CC-1670 (Inventory for Decedent's Estate).
- Basis: `#INITIAL_INVENTORY` tagged assets as of date of death.

## Part 1 – Personal Estate

- WellsFargo Estate Checking: 1,992.00 USD
- Grandfather Clock: 200.00 USD
- Dining Room Table: 500.00 USD
- China Cabinet: 500.00 USD
- Dressers (2): 500.00 USD
- Secretary: 500.00 USD
- Household Miscellaneous Set: 500.00 USD
- Mirrors: 500.00 USD
- Picture Set 1 (2 items): 250.00 USD
- Picture Set 2 (2 items): 250.00 USD
- Other Miscellaneous Grouping: 500.00 USD
- Kitchen Bar Furniture: 500.00 USD
- Forest Lawn Cemetery Plot 1: 900.00 USD
- Forest Lawn Cemetery Plot 2: 900.00 USD
- Springhill Cemetery Plot 2: 127.50 USD
- Springhill Cemetery Plots 3–12 (3,4,5,6,9,10,11,12 @ 102.05 each): 816.40 USD
- Total Cemetery Plots: 2,743.90 USD

Subtotal Tangible Personal Items: 4,700.00 USD
Subtotal Personal Estate (Cash + Tangible + Plots): 1,992.00 + 4,700.00 + 2,743.90 = 9,435.90 USD
Part 1 Total: 9,435.90 USD

## Part 2 – Multiple-Party Accounts

- None (no multiple party bank or CD accounts identified at inventory filing).

## Part 3 – Virginia Real Estate with Power of Sale

- None (no power of sale granted at inventory filing; all Virginia parcels reported in Part 4).

## Part 4 – Other Virginia Real Estate (No Power of Sale)

- 6654 Ethan Allen Lane (VA): 135,500.00 USD
- 4314 Mountain Leaf Court (VA): 183,900.00 USD
- 4828 Ashbury Lane (VA half interest): 81,200.00 USD
- 617 Red Horse Lane (VA): 85,900.00 USD
- 760 Lake Edward Drive (VA): 85,900.00 USD
- 5817 West Hastings Arch (VA): 87,800.00 USD
- 5819 West Hastings Arch (VA): 85,900.00 USD
- 5800 West Hastings Court (VA): 85,900.00 USD
- 5808 West Hastings Arch (VA): 93,000.00 USD
- 5538 New Colony Drive (VA): 105,600.00 USD
- 109 Pennsylvania Ave (VA – Warehouse): 338,300.00 USD
Part 4 Total (Virginia Real Estate): 1,424,000.00 USD

## Part 5 – Non-Virginia Real Estate

- 1613 Clark Ave (OH): 55,100.00 USD
Part 5 Total (Non-Virginia Real Estate): 55,100.00 USD

## Estate Summary (Statutory Totals)

- Estate for Bond (Parts 1 & 3): 9,435.90 USD (Part 3 is zero)
- Estate for Probate Tax (Parts 1, 3 & 4): 9,435.90 + 1,424,000.00 = 1,433,435.90 USD
- Aggregate Inventory Including Non-Virginia (Parts 1,3,4,5): 1,433,435.90 + 55,100.00 = 1,488,535.90 USD

## Cross-Checks (Bean-Query Examples)

```powershell
bean-query MAIN.beancount "SELECT account, sum(position) WHERE tag='INITIAL_INVENTORY' AND account ~ '^Assets:' GROUP BY account ORDER BY account"
bean-query MAIN.beancount "SELECT 'Part1' AS label, sum(position) WHERE tag='INITIAL_INVENTORY' AND (account ~ '^Assets:Personal:' OR account ~ '^Assets:CemeteryPlots:' OR account ~ '^Assets:.*Checking')"
bean-query MAIN.beancount "SELECT 'VA Real Estate (Part4)' AS label, sum(position) WHERE tag='INITIAL_INVENTORY' AND account ~ '^Assets:RealEstate:VA:'"
bean-query MAIN.beancount "SELECT 'Non-VA Real Estate (Part5)' AS label, sum(position) WHERE tag='INITIAL_INVENTORY' AND account ~ '^Assets:RealEstate:OH:'"
bean-query MAIN.beancount "SELECT 'Bond Estate' AS label, sum(position) WHERE tag='INITIAL_INVENTORY' AND (account ~ '^Assets:Personal:' OR account ~ '^Assets:CemeteryPlots:' OR account ~ '^Assets:.*Checking')"
bean-query MAIN.beancount "SELECT 'Probate Tax Estate' AS label, sum(position) WHERE tag='INITIAL_INVENTORY' AND (account ~ '^Assets:Personal:' OR account ~ '^Assets:CemeteryPlots:' OR account ~ '^Assets:.*Checking' OR account ~ '^Assets:RealEstate:VA:')"
```

## Notes & Follow-Ups

- All cemetery plot values now present; no missing amounts.
- Power of sale absent at inventory filing; Virginia parcels properly in Part 4.
- Review Wells Fargo balance to confirm date-of-death valuation.
- Verify no joint (multiple-party) accounts; Part 2 left as none.
- Non-Virginia real estate (Ohio) excluded from probate tax estate but reported in Part 5.

## Certification Prep

- Beneficiaries entitled to copy: William B. West, Timothy J. West, Tami R. Russell, Charles E. Russell.
- Mailing certificate: select option A if any written requests received; else option B.
- Commissioner will review form formatting; values sourced from tagged Beancount ledger.

## Disclaimer

- Values based on 2012 assessment data and internal inventory estimates; adjust if formal appraisals obtained.
- Tag-driven approach allows reproducible extraction; updating tags updates this report automatically.
