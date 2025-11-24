# Timothy West vs Charles Russell - Cross-Reference Checklist

**Date:** November 18, 2025  
**Purpose:** Identify property overlaps, duplicate expenses, and discrepancies between two estate administrations

---

## Properties to Cross-Reference

### 1. 1613 Clark Avenue, Wellsville, OH

**Timothy West Records:**
- Rental income from "Auto Bar" tenant
- Grass cutting by John Moore: $4,130 total (22 payments, 2020-2023)
- Property taxes to Columbiana County Treasurer
- Utilities: Buckeye Water, Village of Wellsville fees

**Questions for Charles Russell Records:**
- [ ] Does SJR estate own 1613 Clark Ave?
- [ ] Any grass cutting expenses in Charles Russell accounting?
- [ ] Any payments to John Moore in Russell records?
- [ ] Property tax records showing ownership timeline
- [ ] Rental income deposits - same property?

**Search Commands:**
```powershell
# Search Russell beancount files
grep -r "1613" C:\Users\charl\AI\EstateLawyer\SJR\data\sources\*.beancount
grep -r "Clark" C:\Users\charl\AI\EstateLawyer\SJR\data\sources\*.beancount
grep -r "John Moore" C:\Users\charl\AI\EstateLawyer\SJR\data\sources\*.beancount
```

---

### 2. 5052 Southern Boulevard, Virginia Beach

**Timothy West Records:**
- Rental income from "Brothers4Life" tenant
- Multiple "warehouse repair" payments to Timothy West himself: ~$3,390
- Roofing: Quality Built Exteriors ($8,655 total)
- HVAC: Jerry's Heating & Cooling, Search LLC ($8,950 total)
- Utilities: Virginia Beach PU, Hampton Roads Sanitation

**Questions for Charles Russell Records:**
- [ ] Does SJR estate own 5052 Southern Blvd?
- [ ] Any warehouse repair expenses in Russell accounting?
- [ ] Any payments to Timothy West for property work?
- [ ] Same roofing/HVAC vendors used by Russell?
- [ ] Compare expense amounts - potential double-billing?

**Search Commands:**
```powershell
grep -r "5052" C:\Users\charl\AI\EstateLawyer\SJR\data\sources\*.beancount
grep -r "Southern" C:\Users\charl\AI\EstateLawyer\SJR\data\sources\*.beancount
grep -r "Brothers4Life" C:\Users\charl\AI\EstateLawyer\SJR\data\sources\*.beancount
grep -r "Quality Built" C:\Users\charl\AI\EstateLawyer\SJR\data\sources\*.beancount
```

---

### 3. 109 Pennsylvania Avenue, Virginia Beach

**Timothy West Records:**
- Rental income from "AJACKS LLC" tenant (~$1,767-$2,162/month)
- Property taxes: City of Virginia Beach Treasurer (~$2,089/year)
- Insurance: State Farm (~$345/year)
- Utilities: Virginia Beach PU
- Paving: Paragon Paving $5,900 (Feb 2021)

**Questions for Charles Russell Records:**
- [ ] Is this the same 109 Penn Ave as "109 Pennsylvania Ave" in Russell's MISSING-DOCS folders?
- [ ] Does Russell manage this property for SJR estate?
- [ ] Any duplicate expenses for paving, insurance, taxes?
- [ ] Compare AJACKS rent amounts

**Search Commands:**
```powershell
grep -r "109" C:\Users\charl\AI\EstateLawyer\SJR\data\sources\*.beancount
grep -r "Pennsylvania" C:\Users\charl\AI\EstateLawyer\SJR\data\sources\*.beancount
grep -r "AJACKS" C:\Users\charl\AI\EstateLawyer\SJR\data\sources\*.beancount
```

**Folder Reference:**
`C:\Users\charl\AI\EstateLawyer\SJR\MISSING-DOCS-STAGING\03-PROPERTY-109-PENN-AVE\`

---

### 4. 4314 Mountainleaf Court, Virginia Beach

**Timothy West Records:**
- Rental income from "Tint Tent" tenant (~$1,472-$1,656/month)
- Property taxes: City of Virginia Beach Treasurer (~$1,078-$1,105/year)
- Insurance: State Farm (~$63/year)

**Questions for Charles Russell Records:**
- [ ] Does SJR estate have any interest in this property?
- [ ] Any Tint Tent payments in Russell records?

**Search Commands:**
```powershell
grep -r "4314" C:\Users\charl\AI\EstateLawyer\SJR\data\sources\*.beancount
grep -r "Mountainleaf" C:\Users\charl\AI\EstateLawyer\SJR\data\sources\*.beancount
grep -r "Tint Tent" C:\Users\charl\AI\EstateLawyer\SJR\data\sources\*.beancount
```

---

### 5. 5048 Southern Boulevard, Virginia Beach

**Timothy West Records:**
- Garage door repair: Jam Garage Doors $550 (May 2021)
- HVAC: Jerry's Heating $1,050 (May 2021), Search LLC $3,400 (Aug 2021)

**Questions:**
- [ ] Related to 5052 Southern Blvd or separate property?
- [ ] Any Russell expenses for this address?

---

## Vendors to Cross-Reference

### Shared Vendors (Both Estates)

#### 1. Commissioner of Accounts
**Timothy West Payments:**
- 2020-12-31: $1,006.00 (2019 First Accounting Filing Fee)
- 2021-07-19: $1,008.00 (Interim Accounting)
- 2022-03-30: $1,008.00
- 2023-03-20: $1,030.00
- 2023-05-22: $247.00

**Charles Russell Records:**
- Compare filing fees and dates
- Both should show separate accountings for different estates
- Verify no duplicate charges

#### 2. Storage (AAAA Self Storage / Storage Mart)
**Timothy West Payments:**
- AAAA Self Storage: ~$348-$378/month (2019-2022)
- Storage Mart: $378.97/month (2022-2023)
- Total: ~$15,000+ over 4 years

**Questions:**
- [ ] Does Russell also pay for estate inventory storage?
- [ ] Same storage facility?
- [ ] Could be storing items from BOTH estates - who should pay?

#### 3. Legal Services (Brian Dolan Law Offices, DolandReid PLLC)
**Timothy West Payments:**
- Brian Dolan: $1,069.82 (Apr 2020), $97.50 (Jun 2020), $1,007.50 (Nov 2020)
- DolandReid: $357.50 (Jul 2021)
- Total: $2,532.32

**Questions:**
- [ ] Does Russell have separate legal counsel?
- [ ] Were these legal fees for disputes BETWEEN estates?
- [ ] Who should bear cost of inter-estate litigation?

---

## Expense Categories to Compare

### Property Taxes

**Timothy West Total:** ~$25,000 over 5 years
- Virginia Beach properties: ~$12,000
- Ohio properties: ~$3,000

**Russell Total:** Need to calculate from beancount files

**Analysis:**
```powershell
# Extract all property tax payments from Russell files
grep -r "PropertyTax\|Treasurer" C:\Users\charl\AI\EstateLawyer\SJR\data\sources\*.beancount
```

### Insurance Premiums

**Timothy West Total:** ~$8,500 over 5 years
- Allstate: ~$1,800/year for 1613 Clark Ave
- State Farm: ~$400/year for 109 Penn Ave + ~$70/year for 4314 Mountainleaf
- Liberty Mutual: $1,185/year (VA Admin Bond)

**Russell Total:** Need to calculate

**Check for Duplicate Policies:**
- Same properties insured twice?
- Compare policy numbers and coverage dates

### Utilities

**Timothy West Total:** ~$35,000 over 5 years
- Virginia Beach Public Utilities
- Hampton Roads Sanitation
- Columbia Gas of Ohio
- Buckeye Water

**Russell Total:** Need to calculate

**Analysis:**
If properties overlap, utilities should NOT be paid by both estates for same dates.

---

## Banking Cross-Reference

### Check for Transfers Between Estates

**Search for:**
1. Charles Russell payments TO Timothy West
2. Timothy West payments TO Charles Russell
3. Payments to/from "Sarah J. Russell Estate"
4. Payments to/from "William West Estate"

**Commands:**
```powershell
# In Timothy West beancount
grep -i "charles russell" timothy-west-estate-transactions.beancount

# In Russell beancount files
grep -ri "timothy west\|tim west" C:\Users\charl\AI\EstateLawyer\SJR\data\sources\*.beancount
grep -ri "william west" C:\Users\charl\AI\EstateLawyer\SJR\data\sources\*.beancount
```

**Timothy West Shows:**
- 2019-02-20: Check 266 - Charles Russell $41.42

**Question:** What was this payment for? Is it documented in Russell's records?

---

## Timeline Analysis

### Property Acquisition/Sale Dates

Need to establish:
1. When did SJR estate acquire each property?
2. When did William West estate acquire each property?
3. Any overlap in ownership?
4. Sale dates for any properties

**Sources:**
- Property deeds
- Annual accountings (11 files from chico.russell@gmail.com)
- HUD statements for sales
- Probate court records

### Administrative Period Comparison

**Sarah J. Russell Estate:**
- Date of Death: October 6, 2012
- Administrator Appointed: Charles Russell (date?)
- Status: Open (as of Nov 2025)
- Duration: 13+ years

**William West Estate:**
- Date of Death: Unknown (need to verify)
- Administrator Appointed: Timothy West (date?)
- Banking Period: 2018-2023 (per CSV)
- Status: Unknown

**Overlap Period:** The time when BOTH estates were active
- This is the critical period for identifying duplicate expenses
- Any property owned by BOTH estates = major red flag

---

## Red Flags to Investigate

### High Priority

1. **1613 Clark Avenue Grass Cutting**
   - If Russell also paid for grass cutting at this property
   - AND Timothy West paid John Moore $4,130
   - = Double-billing or property ownership dispute

2. **5052 Southern Blvd Warehouse Repairs**
   - Timothy West paid himself $3,390 for "warehouse repair"
   - If Russell also has expenses for this property
   - = Either double-billing or Tim charging for personal labor on estate property

3. **Storage Costs**
   - Timothy West: $15,000+ in storage over 4 years
   - If storing items from BOTH estates, cost should be split
   - If storing only William West items, why so expensive?

4. **Legal Fees**
   - If legal work was for disputes BETWEEN the two estates
   - Costs should be allocated fairly
   - Not one estate bearing full burden while other benefits

### Medium Priority

5. **Utility Overlaps**
   - Same property, same date range, both estates paying utilities = impossible

6. **Property Tax Duplicates**
   - Only one estate should pay taxes for a given property/year
   - Check for overlapping tax years

7. **Insurance Policy Overlaps**
   - Same property insured by both estates = waste
   - One policy should be cancelled and cost reimbursed

---

## Analysis Workflow

### Step 1: Property Ownership Verification (Week 1)
```
[ ] Search Russell beancount files for all addresses
[ ] Review MISSING-DOCS-STAGING folder structure
[ ] Check property deeds/titles in received documents
[ ] Create property ownership timeline spreadsheet
```

### Step 2: Vendor Payment Comparison (Week 1-2)
```
[ ] Extract all vendor payments from Russell files
[ ] Compare vendor lists between estates
[ ] Flag any shared vendors with date overlaps
[ ] Calculate potential duplicate amounts
```

### Step 3: Expense Category Analysis (Week 2)
```
[ ] Sum property taxes by property for each estate
[ ] Sum insurance by property for each estate
[ ] Sum utilities by property/date for each estate
[ ] Identify overlaps and calculate overcharges
```

### Step 4: Create Cross-Reference Report (Week 2-3)
```
[ ] Document all property overlaps
[ ] List all duplicate expenses with amounts
[ ] Calculate total overcharge/double-billing
[ ] Prepare evidence for court filing
```

### Step 5: Legal Action (Week 3-4)
```
[ ] Draft formal objection to Timothy West accounting
[ ] Include cross-reference findings as exhibits
[ ] Request court hearing for surcharge determination
[ ] Demand reimbursement for duplicate expenses
```

---

## Expected Outcomes

### Best Case (No Overlaps)
- Properties are completely separate
- No duplicate expenses found
- Timothy West's problematic payments stand alone as $38,385.15 issue

### Moderate Case (Some Overlaps)
- One or two properties shared
- Some duplicate utilities/taxes during transition period
- Add $5,000-$15,000 to problematic amount
- Total claim: $43,000-$53,000

### Worst Case (Significant Overlaps)
- Multiple properties managed by both estates
- Systematic double-billing over several years
- Timothy West charging for work on Russell's properties
- Add $25,000-$50,000 to problematic amount
- Total claim: $63,000-$88,000+

---

## Tools and Scripts

### Property Search Script
```powershell
# Create comprehensive property search
$properties = @("1613 Clark", "5052 Southern", "109 Penn", "4314 Mountain")
$beancountFiles = Get-ChildItem "C:\Users\charl\AI\EstateLawyer\SJR\data\sources\" -Filter "*.beancount"

foreach ($prop in $properties) {
    Write-Host "`n=== Searching for: $prop ===" -ForegroundColor Cyan
    foreach ($file in $beancountFiles) {
        $matches = Select-String -Path $file.FullName -Pattern $prop -CaseSensitive:$false
        if ($matches) {
            Write-Host "`nFound in: $($file.Name)" -ForegroundColor Yellow
            $matches | ForEach-Object { $_.Line }
        }
    }
}
```

### Vendor Comparison Script
```powershell
# Extract unique vendors from Timothy West
$timVendors = @{}
Get-Content "timothy-west-estate-transactions.beancount" | 
    Where-Object { $_ -match 'Expenses:Estate:WilliamWest' } |
    ForEach-Object { 
        if ($_ -match 'Expenses:Estate:WilliamWest:([^:]+):([^:]+)') {
            $category = $matches[1]
            if (-not $timVendors.ContainsKey($category)) {
                $timVendors[$category] = 1
            }
        }
    }

# Search Russell files for same categories
foreach ($category in $timVendors.Keys) {
    Write-Host "Checking for: $category"
    grep -r $category C:\Users\charl\AI\EstateLawyer\SJR\data\sources\*.beancount
}
```

---

## Documentation to Preserve

1. **Property Deeds** - Establish ownership timeline
2. **Annual Accountings** - Show what each estate reported
3. **Bank Statements** - Verify actual transactions
4. **Vendor Invoices** - Prove duplicate charges
5. **Email Communications** - Document disputes and hostility
6. **Court Orders** - Show what was approved/denied
7. **This Analysis** - Foundation for legal action

---

**Next Action:** Begin Step 1 - Property Ownership Verification

Search Russell beancount files for the four key addresses and document findings.

---

**Prepared By:** AI Estate Analysis System  
**For:** Charles Russell, Administrator, Estate of Sarah J. Russell  
**Date:** November 18, 2025
