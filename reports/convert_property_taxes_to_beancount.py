#!/usr/bin/env python3
"""
Convert SJR Estate Property Tax Bills to Beancount Format

This script processes the property tax bill Excel file and creates beancount
entries for each tax bill as a liability (payable) that can be reconciled
against actual payments from bank statements.

Author: Estate Analysis System
Date: 2025-11-18
"""

import pandas as pd
from datetime import datetime
from decimal import Decimal

# Input/Output files
EXCEL_INPUT = r"C:\Users\charl\AI\EstateLawyer\SJR\data\_PROCESSED_SJR Estate City Personal Property Taxes.xlsx"
BEANCOUNT_OUTPUT = r"C:\Users\charl\AI\EstateLawyer\SJR\data\sources\sjr-estate-property-tax-bills.beancount"

def sanitize_address(address):
    """Clean up property address for account names"""
    if pd.isna(address):
        return "Unknown"
    # Remove special characters, convert to camelcase
    clean = address.upper()
    clean = clean.replace('PENNSYLVANIA', 'Penn')
    clean = clean.replace('MOUNTAINLEAF', 'Mountainleaf')
    clean = clean.replace('ASHBURY', 'Ashbury')
    clean = clean.replace('COLONY', 'Colony')
    clean = clean.replace('HASTINGS', 'Hastings')
    clean = clean.replace('EDWARD', 'Edward')
    clean = clean.replace(' AVE', 'Ave')
    clean = clean.replace(' CT', 'Ct')
    clean = clean.replace(' LN', 'Ln')
    clean = clean.replace(' DR', 'Dr')
    clean = clean.replace(' ARCH', 'Arch')
    clean = clean.replace(' ', '')
    clean = clean.replace('.', '')
    clean = clean.replace('W', 'West')
    return clean

def convert_property_taxes_to_beancount():
    """Main conversion function"""
    print("=" * 80)
    print("SJR ESTATE PROPERTY TAX BILLS - EXCEL TO BEANCOUNT CONVERSION")
    print("=" * 80)
    
    # Read Excel file
    df = pd.read_excel(EXCEL_INPUT)
    
    # Filter out summary rows (rows with NaN addresses are summary totals)
    df_bills = df[df['Address'].notna()].copy()
    
    print(f"\nTotal tax bills found: {len(df_bills)}")
    print(f"Properties: {df_bills['Address'].nunique()}")
    print(f"\nProcessing bills...")
    
    # Generate account names for each property
    property_accounts = {}
    for address in df_bills['Address'].unique():
        clean_name = sanitize_address(address)
        property_accounts[address] = clean_name
        print(f"  {address} -> {clean_name}")
    
    entries = []
    stats = {
        'total_bills': 0,
        'total_amount': Decimal('0'),
        'paid_bills': 0,
        'unpaid_bills': 0,
        'paid_amount': Decimal('0'),
        'unpaid_amount': Decimal('0')
    }
    
    # Header
    header = '''
; ============================================================================
; SJR ESTATE PROPERTY TAX BILLS - VIRGINIA BEACH CITY TAXES
; ============================================================================
; Source: _PROCESSED_SJR Estate City Personal Property Taxes.xlsx
; Conversion Date: 2025-11-18
; Converted By: Estate Analysis System for Charles Russell
;
; IMPORTANT: These are official tax bills from Virginia Beach for properties
; in the Sarah J. Russell estate. The bills include:
; - Original tax assessments for 2011 and 2012
; - Penalties and interest for late payment
; - Payment information (2011 bills paid 2015-09-02, 2012 bills remain unpaid)
;
; Properties Included:
; - 109 Pennsylvania Ave (also in Timothy West estate - OVERLAP)
; - 4314 Mountainleaf Ct
; - 4828 Ashbury Ln
; - 5538 New Colony Dr
; - 5817 W Hastings Arch
; - 5819 W Hastings Arch
; - 760 Lake Edward Dr
;
; Total Tax Bills: $31,496.03
; - 2011 taxes (paid): $16,823.20
; - 2012 taxes (unpaid): $14,672.83
;
; Use these bills to:
; 1. Verify Timothy West's property tax payments for 109 Penn Ave
; 2. Cross-reference against Charles Russell's bank statements
; 3. Allocate tax liabilities for property sales
; 4. Document unpaid 2012 tax obligations
; ============================================================================

option "title" "SJR Estate Property Tax Bills"
option "operating_currency" "USD"

; Liability accounts for unpaid taxes
2011-01-01 open Liabilities:Estate:SarahJRussell:PropertyTaxesPayable USD

; Property-specific expense accounts
'''
    
    # Add account openings for each property
    for address, account_name in sorted(property_accounts.items()):
        header += f'2011-01-01 open Expenses:Estate:SarahJRussell:PropertyTaxes:{account_name} USD\n'
    
    header += '\n; ============================================================================\n'
    header += '; TAX BILL ENTRIES\n'
    header += '; ============================================================================\n\n'
    
    # Process each bill
    for idx, row in df_bills.iterrows():
        address = row['Address']
        year = int(row['Year']) if pd.notna(row['Year']) else None
        bill_number = str(int(row['BillNumber'])) if pd.notna(row['BillNumber']) else 'Unknown'
        amount_due = Decimal(str(row['Amount Due'])) if pd.notna(row['Amount Due']) else Decimal('0')
        penalty = Decimal(str(row['Penalty'])) if pd.notna(row['Penalty']) else Decimal('0')
        interest = Decimal(str(row['Interest'])) if pd.notna(row['Interest']) else Decimal('0')
        date_paid = row['Date Paid']
        check_number = str(int(row['Check Number'])) if pd.notna(row['Check Number']) else None
        
        if not year or amount_due == 0:
            continue
        
        account_name = property_accounts[address]
        
        # Determine bill date (estimate as July 1 of tax year for real estate taxes)
        bill_date = f"{year}-07-01"
        
        stats['total_bills'] += 1
        stats['total_amount'] += amount_due
        
        # Create entry for the tax bill as a liability
        description = f"Property Tax Bill {bill_number} - {address} - {year}"
        if penalty > 0 or interest > 0:
            description += f" (includes ${penalty:.2f} penalty + ${interest:.2f} interest)"
        
        entry = f'{bill_date} * "{description}"\n'
        entry += f'  Expenses:Estate:SarahJRussell:PropertyTaxes:{account_name}    {amount_due:.2f} USD\n'
        entry += f'  Liabilities:Estate:SarahJRussell:PropertyTaxesPayable\n\n'
        
        entries.append(entry)
        
        # If paid, create payment entry
        if pd.notna(date_paid):
            payment_date = pd.to_datetime(date_paid).strftime('%Y-%m-%d')
            payment_desc = f"Payment - Property Tax {year} - {address}"
            if check_number:
                payment_desc = f"Check {check_number} - {payment_desc}"
            
            payment_entry = f'{payment_date} * "{payment_desc}"\n'
            payment_entry += f'  Liabilities:Estate:SarahJRussell:PropertyTaxesPayable    {amount_due:.2f} USD\n'
            payment_entry += f'  Assets:Estate:SarahJRussell:BankAccount\n'
            payment_entry += f'  ; Original bill date: {bill_date}\n'
            payment_entry += f'  ; Bill number: {bill_number}\n\n'
            
            entries.append(payment_entry)
            
            stats['paid_bills'] += 1
            stats['paid_amount'] += amount_due
        else:
            stats['unpaid_bills'] += 1
            stats['unpaid_amount'] += amount_due
    
    # Write to output file
    with open(BEANCOUNT_OUTPUT, 'w', encoding='utf-8') as f:
        f.write(header)
        f.write('\n'.join(entries))
        
        # Add closing summary
        f.write('; ============================================================================\n')
        f.write('; CONVERSION SUMMARY\n')
        f.write('; ============================================================================\n')
        f.write(f'; Total Bills: {stats["total_bills"]}\n')
        f.write(f'; Total Amount: ${stats["total_amount"]:,.2f}\n')
        f.write(f';\n')
        f.write(f'; Paid Bills: {stats["paid_bills"]} = ${stats["paid_amount"]:,.2f}\n')
        f.write(f'; Unpaid Bills: {stats["unpaid_bills"]} = ${stats["unpaid_amount"]:,.2f}\n')
        f.write(f';\n')
        f.write(f'; Outstanding Liability: ${stats["unpaid_amount"]:,.2f}\n')
        f.write('; ============================================================================\n')
    
    # Print summary
    print(f"\n✓ Conversion Complete!")
    print(f"\nStatistics:")
    print(f"  Total Bills: {stats['total_bills']}")
    print(f"  Total Amount: ${stats['total_amount']:,.2f}")
    print(f"\n  Paid Bills: {stats['paid_bills']} = ${stats['paid_amount']:,.2f}")
    print(f"  Unpaid Bills: {stats['unpaid_bills']} = ${stats['unpaid_amount']:,.2f}")
    print(f"\n  Outstanding Liability: ${stats['unpaid_amount']:,.2f}")
    print(f"\nOutput: {BEANCOUNT_OUTPUT}")
    print(f"\nNOTE: 109 Pennsylvania Ave appears in BOTH estates!")
    print(f"      Cross-reference with Timothy West's tax payments for this property.")
    print("=" * 80)

if __name__ == '__main__':
    convert_property_taxes_to_beancount()
