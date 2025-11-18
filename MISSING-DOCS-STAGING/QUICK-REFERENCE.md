# Quick Reference Card - Missing Document Categories

## 730 Missing Files Breakdown

| Category | Files | % | Priority |
|----------|-------|---|----------|
| 01-BANKING | 392 | 54% | ⭐⭐⭐ HIGH |
| 09-ESTATE-EXPENSES | 107 | 15% | ⭐⭐ MEDIUM |
| 02-ADMINISTRATION | 149 | 20% | ⭐⭐ MEDIUM |
| 10-OPENING-SCANS | 66 | 9% | ⭐ LOW |
| 03-PROPERTY-109-PENN-AVE | 23 | 3% | ⭐ LOW |
| 04-PROPERTY-1613-CLARK-AVE | 33 | 5% | ⭐ LOW |
| 05-PROPERTIES-WEST-HASTINGS | 20 | 3% | ⭐ LOW |
| 06-OTHER-PROPERTIES | 28 | 4% | ⭐ LOW |
| 07-INSURANCE | 13 | 2% | ⭐ LOW |
| 08-SERVICES-GENERAL | 20 | 3% | ⭐ LOW |
| 11-TO-BE-SORTED | 10 | 1% | ⭐ LOW |

## File Type Distribution

- **PNG (Check Images):** 493 files (68%)
- **PDF (Documents):** 140 files (19%)
- **JPG (Photos/Receipts):** 97 files (13%)

## Quick Identification Guide

### If you see...

**Check numbers (1000-1200 series)**
- → `01-BANKING/Check-Images/`
- PNG files, Wells Fargo checks

**Receipt with "CharlesRussell" or "Reimbursement"**
- → `02-ADMINISTRATION/Reimbursements-CharlesRussell/`

**"Hours" or time tracking**
- → `02-ADMINISTRATION/Time-Hours-Documentation/`

**"5052 Southern" or "109 Pennsylvania"**
- → `03-PROPERTY-109-PENN-AVE/`

**"1613 Clark" (Ohio)**
- → `04-PROPERTY-1613-CLARK-AVE/`

**"West Hastings" (5808, 5817, 5819)**
- → `05-PROPERTIES-WEST-HASTINGS/[specific-property]/`

**Home Depot, Lowes, Harbor Freight**
- → `09-ESTATE-EXPENSES/Supplies-Materials/`

**Storage unit receipt**
- → `09-ESTATE-EXPENSES/Storage-Fees/`

**Insurance (State Farm, Ohio Casualty, etc.)**
- → `07-INSURANCE/[provider]/`

**Water bill, HRSD, sewage**
- → Property-specific folder under utilities

**"2012_scans" or "Opening"**
- → `10-OPENING-SCANS/`

**"TO_BE_SORTED" in path**
- → `11-TO-BE-SORTED/Needs-Classification/`

## Most Common Missing Patterns

1. **`check_images\####.png`** (392 files)
   - Check numbers: 1000-1200+
   - Location: 01-BANKING/Check-Images/

2. **`CharlesRussell\NeedsReimbursement\`** (99 files)
   - Admin reimbursement receipts
   - Location: 02-ADMINISTRATION/Reimbursements-CharlesRussell/

3. **`Administration\Hours\`** (50 files)
   - Time tracking documents
   - Location: 02-ADMINISTRATION/Time-Hours-Documentation/

4. **`2012_scans\`** (27 files)
   - Initial estate documents
   - Location: 10-OPENING-SCANS/2012-Scans/

5. **`_LATEST_SCANS\2012\`** (24 files)
   - More 2012 opening docs
   - Location: 10-OPENING-SCANS/Latest-Scans-2012/

## Workflow

```
FIND FILE → IDENTIFY TYPE → CHECK DATE → MATCH TO CATEGORY → PLACE IN SUBFOLDER
```

## Reference Files

- **MISSING-FILES-MASTER-LIST.csv** - Full list with account codes and line numbers
- **README.md** - Detailed instructions
- **Each category folder has README.md** - Specific guidance

## After Placing Files

1. Note the file in the category's README or a log
2. When you have a batch, copy to proper H:\ location
3. Update Beancount paths as needed
4. Re-run verification script

---
**Location:** `C:\Users\charl\AI\EstateLawyer\SJR\MISSING-DOCS-STAGING\`
