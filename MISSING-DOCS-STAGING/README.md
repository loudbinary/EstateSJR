# Missing Estate Documents Staging Area

**Created:** November 15, 2025  
**Purpose:** Organize 730 missing document references from Beancount accounting  
**Estate:** Sarah Jane Russell (DoD: October 6, 2012)

## Overview

This staging area is organized to help you quickly place documents as you find them. The structure matches the Beancount account categories to make it easy to update the accounting records.

**Total Missing:** 730 files
- **Check Images (PNG):** 493 files
- **Scanned Documents (PDF):** 140 files  
- **Photos/Receipts (JPG):** 97 files

## Directory Structure

### 01-BANKING (392 files) ⭐ HIGHEST PRIORITY
**Most missing files are check images**

- `Check-Images/` - Wells Fargo check images (1000-1200 series)
- `Bank-Statements/` - Monthly bank statements
- `Deposit-Receipts/` - Deposit slips and receipts
- `ATM-Withdrawals/` - ATM transaction records

**Common filenames:**
- `check_images\1xxx.png` (check numbers 1000-1200+)
- Pattern: `Z:\\_EstateClosing\\CURRENT\\_ESTATEDOCUMENTS\\Assets\\Estate\\Banking\\Wellsfargo\\Checks\\check_images\\####.png`

### 02-ADMINISTRATION (149 files)
**Charles Russell reimbursements and time tracking**

- `Reimbursements-CharlesRussell/` - Receipts needing reimbursement (99 files)
- `Time-Hours-Documentation/` - Time tracking documentation (50 files)
- `Gas-Tolls-Receipts/` - Travel expense receipts
- `Early-Disbursements/` - Early distribution records

**Common patterns:**
- `dispursements\\beneficiaries\\CharlesRussell\\NeedsReimbursement\\`
- `Liabilities\\Administration\\Hours\\`
- Dates: 2012-2017

### 03-PROPERTY-109-PENN-AVE (23 files)
**5052 Southern Blvd (Virginia Beach)**

- `Water-Bills/` - City of VA Beach water bills
- `Sewage-HRSD/` - HRSD sewage bills
- `Utilities/` - Power, other utilities
- `Property-Taxes/` - Real estate tax bills
- `Services-Repairs/` - Service provider receipts

**Common patterns:**
- `5052 Southern Blvd WATER - MM-DD-YYYY.pdf`
- `Assets\\109PennsylvaniaAve\\`

### 04-PROPERTY-1613-CLARK-AVE (33 files)
**Ohio rental property**

- `Property-Management/` - Anna Cianni, Timothy West management docs
- `Utilities-Gas-Power-Water/` - All utility bills
- `Property-Taxes/` - Ohio property taxes
- `Services/` - Repairs and services

### 05-PROPERTIES-WEST-HASTINGS (20 files)
**Townhouse properties**

- `5808-West-Hastings/` - Services, mortgage
- `5817-West-Hastings/` - Services, administration
- `5819-West-Hastings/` - Services, property taxes

### 06-OTHER-PROPERTIES (28 files)
**Additional estate properties**

Each subfolder for:
- 5538 New Colony Drive
- 5800 West Hastings Court
- 617 Red Horse Lane (fire damage)
- 760 Lake Edward Drive
- 4314 Mountain Leaf Court
- 6654 Ethan Allen Lane
- 4828 Ashbury Lane

### 07-INSURANCE (13 files)
**Insurance policies and receipts**

By provider:
- State Farm
- Ohio Casualty
- Northern Neck
- Travelers

**Pattern:** `Expenses\\INSURANCE\\`

### 08-SERVICES-GENERAL (20 files)
**Services across multiple properties**

- HVAC/Heating/AC
- Plumbing
- Electrical
- Lawn Care
- Pest Control

**Pattern:** `Expenses\\Services\\`

### 09-ESTATE-EXPENSES (107 files)
**General estate operation costs**

- `Supplies-Materials/` - Home Depot, Lowes, Harbor Freight
- `Storage-Fees/` - Monthly storage unit fees
- `Office-Supplies/` - Office supplies, software
- `Legal-Fees/` - Attorney fees
- `Probate-Costs/` - Court filing fees
- `Equipment/` - Tools and equipment purchases

### 10-OPENING-SCANS (66 files)
**Initial estate documents from 2012**

- `2012-Scans/` - Original scans from estate opening
- `Latest-Scans-2012/` - Additional 2012 documentation
- `Opening-Balances/` - Initial inventory items
- `Estate-Inventory/` - Inventory documentation

**Patterns:**
- `2012_scans\\`
- `_LATEST_SCANS\\2012\\`
- `Equity\\SJR\\Opening-Balances\\`

### 11-TO-BE-SORTED (10 files)
**Documents that need classification**

- `Needs-Classification/` - Unclear purpose
- `Multiple-Possible-Accounts/` - Could belong to multiple accounts
- `Review-Required/` - Need additional information

**Pattern:** `_ESTATE_TO_BE_SORTED_AND_MERGED\\`

## How to Use This Staging Area

### When You Find a Document:

1. **Identify the document type** (check, receipt, bill, etc.)
2. **Check the date** on the document
3. **Look for account clues** (property address, payee, description)
4. **Place in appropriate category folder**
5. **Use subfolder that best matches** the document purpose

### After Placing Documents:

Once you've placed files in the staging area, you can:

1. **Match to Beancount** using `MISSING-FILES-MASTER-LIST.csv`
2. **Update paths** in the Beancount files
3. **Copy to proper location** in `H:\_EstateClosing\CURRENT\_ESTATEDOCUMENTS\`
4. **Re-run verification** to update the master sheet

## Reference Files

- **MISSING-FILES-MASTER-LIST.csv** - Complete list of all 730 missing files with:
  - Account code
  - Account category
  - Expected Z:\ path (convert to H:\ for actual location)
  - Source Beancount file
  - Line number in Beancount file

## Search Tips

### By Check Number
If you find check image #1042:
- Look in `01-BANKING/Check-Images/`
- Search `MISSING-FILES-MASTER-LIST.csv` for "1042.png"
- Account code will tell you what it was for

### By Date
If you find a 2013-02-15 receipt:
- Search CSV for "2013-02-15"
- Account code shows which property/expense
- Place in matching category folder

### By Property Address
If you see "109 Pennsylvania" or "5052 Southern":
- Goes in `03-PROPERTY-109-PENN-AVE/`
- Find subfolder by document type (water bill, tax, etc.)

### By Vendor/Payee
- "Home Depot" → `09-ESTATE-EXPENSES/Supplies-Materials/`
- "HRSD" → `03-PROPERTY-109-PENN-AVE/Sewage-HRSD/`
- "State Farm" → `07-INSURANCE/StateFarm/`

## Priority Order for Finding Files

1. ⭐ **Banking/Check Images** (392 files - 54% of missing)
   - Look for: `check_images` folders, PNG files numbered 1000-1200
   
2. ⭐ **Administrator Reimbursements** (99 files - 14% of missing)
   - Look for: CharlesRussell folders, NeedsReimbursement folders
   
3. **Estate Expenses** (107 files - 15% of missing)
   - Supplies, storage, office, legal receipts
   
4. **2012 Opening Scans** (66 files - 9% of missing)
   - Early estate documents, initial inventory
   
5. **Properties** (127 files total across all properties)
   - Utility bills, property taxes, service receipts

## File Naming Suggestions

When placing found files, consider renaming for clarity:
- Original: `Scan0123.pdf`
- Better: `2013-02-15_WaterBill_109PennAve.pdf`

This makes future searching easier!

## Next Steps After Organization

Once documents are organized in staging:
1. Copy to proper `H:\_EstateClosing\CURRENT\_ESTATEDOCUMENTS\` location
2. Update Beancount document references (Z:\ to H:\ path)
3. Re-run verification script: `verify-docs.ps1`
4. Generate updated `estate-document-master-sheet.csv`
5. Proceed with accounting report generation

---

**Questions?** Refer to `ESTATE-DOCUMENT-ANALYSIS.md` in the Beancount directory for complete account structure details.
