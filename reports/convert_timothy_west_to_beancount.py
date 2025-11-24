#!/usr/bin/env python3
"""
Convert Timothy West Estate Accounting CSV to Beancount Format

This script processes Timothy West's estate banking transactions and converts them
to beancount format, flagging problematic transactions for review.

Author: Estate Analysis System
Date: 2025-11-18
"""

import csv
import re
from datetime import datetime
from decimal import Decimal

# Input/Output files
CSV_INPUT = r"C:\Users\charl\AI\EstateLawyer\SJR\data\Timothy West Estate Accounting - AllTransactionsFixedUp.csv"
BEANCOUNT_OUTPUT = r"C:\Users\charl\AI\EstateLawyer\SJR\data\sources\timothy-west-estate-transactions.beancount"

# Problematic payees for flagging
# NOTE: Timothy A. West and Timothy Alan West are the ADMINISTRATOR'S SON doing legitimate labor
# They should NOT be flagged as problematic
PROBLEMATIC_PAYEES = {
    'timothy_west_admin': ['Tim West', 'Timothy J. West', 'Timothy Jay West', 'TJW'],
    'john_moore': ['John Moore'],
    'shelby_west': ['Shelby West'],
    'alan_white': ['Alan White', 'Alan More'],
    # Newly added: Estate-funded personal vehicle repairs benefiting administrator personally
    'personal_vehicle_repairs': ['Ray Skillman', 'Hometown Transmission']
}

# Legitimate labor by Timothy A. West (son)
LEGITIMATE_LABOR = ['Timothy A. West', 'Timothy Alan West']

# Account mappings
PAYEE_ACCOUNTS = {
    # Rental Income
    'AJACKS': ('Income:Estate:WilliamWest:RentalIncome:109PennsylvaniaAve', ''),
    'Auto Bar': ('Income:Estate:WilliamWest:RentalIncome:1613ClarkAve', ''),
    'Brothers4Life': ('Income:Estate:WilliamWest:RentalIncome:5052SouthernBlvd', ''),
    'Tint Tent': ('Income:Estate:WilliamWest:RentalIncome:4314MountainleafCourt', ''),
    'Fresh Fabrication': ('Income:Estate:WilliamWest:RentalIncome:Other', ''),
    
    # Utilities
    'Virginia Beach Public Utilities': ('Expenses:Estate:WilliamWest:Utilities:Electric', ''),
    'Virginia Public Utilities': ('Expenses:Estate:WilliamWest:Utilities:Electric', ''),
    'CoVB PU': ('Expenses:Estate:WilliamWest:Utilities:Electric', ''),
    'CoVb PU': ('Expenses:Estate:WilliamWest:Utilities:Electric', ''),
    'City of Virginia Beach Public Utilities': ('Expenses:Estate:WilliamWest:Utilities:Electric', ''),
    'Hampton Roads Sanitation': ('Expenses:Estate:WilliamWest:Utilities:Sewage', ''),
    'HRSD': ('Expenses:Estate:WilliamWest:Utilities:Sewage', ''),
    'Dominion': ('Expenses:Estate:WilliamWest:Utilities:Electric', ''),
    'AEP': ('Expenses:Estate:WilliamWest:Utilities:Electric', ''),
    'American Electric Power': ('Expenses:Estate:WilliamWest:Utilities:Electric', ''),
    'Columbia Gas': ('Expenses:Estate:WilliamWest:Utilities:Gas', ''),
    'Buckeye Water': ('Expenses:Estate:WilliamWest:Utilities:Water', ''),
    
    # Insurance
    'Allstate': ('Expenses:Estate:WilliamWest:Insurance:Property', ''),
    'State Farm': ('Expenses:Estate:WilliamWest:Insurance:Property', ''),
    'Liberty Mutual': ('Expenses:Estate:WilliamWest:Insurance:Bond', '#VA_ADMIN_BOND'),
    
    # Property Taxes
    'City Treasurer': ('Expenses:Estate:WilliamWest:PropertyTaxes:VirginiaBeach', ''),
    'CoVb Treasurer': ('Expenses:Estate:WilliamWest:PropertyTaxes:VirginiaBeach', ''),
    'CoVB Treasurer': ('Expenses:Estate:WilliamWest:PropertyTaxes:VirginiaBeach', ''),
    'Columbiana County Treasurer': ('Expenses:Estate:WilliamWest:PropertyTaxes:Ohio', ''),
    'Village of Wellsville': ('Expenses:Estate:WilliamWest:PropertyTaxes:Ohio', ''),
    
    # Storage
    'AAAA Self Storage': ('Expenses:Estate:WilliamWest:Storage:EstateInventory', ''),
    'Storage Mart': ('Expenses:Estate:WilliamWest:Storage:EstateInventory', ''),
    'Storagemart': ('Expenses:Estate:WilliamWest:Storage:EstateInventory', ''),
    
    # Legal/Professional
    'Commissioner of Accounts': ('Expenses:Estate:WilliamWest:Professional:CommissionerFees', '#COURT_FILING'),
    'Brian Dolan': ('Expenses:Estate:WilliamWest:Professional:Legal', ''),
    'DolandReid': ('Expenses:Estate:WilliamWest:Professional:Legal', ''),
    
    # Maintenance & Repairs
    'The Home Depot': ('Expenses:Estate:WilliamWest:Maintenance:Supplies', ''),
    'Home Depot': ('Expenses:Estate:WilliamWest:Maintenance:Supplies', ''),
    'Lowe\'s': ('Expenses:Estate:WilliamWest:Maintenance:Supplies', ''),
    'Ace Hardware': ('Expenses:Estate:WilliamWest:Maintenance:Supplies', ''),
    '84 Lumber': ('Expenses:Estate:WilliamWest:Maintenance:Supplies', ''),
    'Jerry\'s Heating': ('Expenses:Estate:WilliamWest:Maintenance:HVAC', ''),
    'Search LLC': ('Expenses:Estate:WilliamWest:Maintenance:HVAC', ''),
    'Jam Garage': ('Expenses:Estate:WilliamWest:Maintenance:GarageDoor', ''),
    'Eastern Plumbing': ('Expenses:Estate:WilliamWest:Maintenance:Plumbing', ''),
    'Quality Built': ('Expenses:Estate:WilliamWest:Maintenance:Roofing', ''),
    'Paragon Paving': ('Expenses:Estate:WilliamWest:Maintenance:Paving', ''),
    'Hercules Fence': ('Expenses:Estate:WilliamWest:Maintenance:Fencing', ''),
    'Scott Stuck': ('Expenses:Estate:WilliamWest:Maintenance:Contractor', ''),
    
    # FLAGGED - Problematic Transactions
    'Tim West': ('Expenses:Estate:WilliamWest:AdministratorFees:TimothyWest', '#PROBLEMATIC #SELF_DEALING #NO_APPROVAL'),
    'Timothy J. West': ('Expenses:Estate:WilliamWest:AdministratorFees:TimothyWest', '#PROBLEMATIC #SELF_DEALING #NO_APPROVAL'),
    'Timothy Jay West': ('Expenses:Estate:WilliamWest:AdministratorFees:TimothyWest', '#PROBLEMATIC #SELF_DEALING #NO_APPROVAL'),
    'TJW': ('Expenses:Estate:WilliamWest:AdministratorFees:TimothyWest', '#PROBLEMATIC #SELF_DEALING #NO_APPROVAL'),
    
    # LEGITIMATE LABOR - Timothy A. West (Son)
    'Timothy A. West': ('Expenses:Estate:WilliamWest:Maintenance:Labor:TimothyAWest', ''),
    'Timothy Alan West': ('Expenses:Estate:WilliamWest:Maintenance:Labor:TimothyAWest', ''),
    
    'John Moore': ('Expenses:Estate:WilliamWest:Maintenance:GrassCutting', '#PROBLEMATIC #EXCESSIVE_CHARGE'),
    'Shelby West': ('Expenses:Estate:WilliamWest:AdministratorFees:ShelbyWest', '#PROBLEMATIC #CONFLICT_OF_INTEREST #NO_APPROVAL'),
    'Alan White': ('Expenses:Estate:WilliamWest:Other:AlanWhite', '#PROBLEMATIC #CONFLICT_OF_INTEREST #NO_APPROVAL'),
    
    # Trash/Waste
    'Dailey\'s': ('Expenses:Estate:WilliamWest:Utilities:Trash', ''),
    'Ohio Valley Waste': ('Expenses:Estate:WilliamWest:Utilities:Trash', ''),
    
    # Office/Supplies
    'Office Depot': ('Expenses:Estate:WilliamWest:Office:Supplies', ''),
    'Walmart': ('Expenses:Estate:WilliamWest:Office:Supplies', ''),
    'USPS': ('Expenses:Estate:WilliamWest:Office:Postage', ''),
    
    # Vehicle/Gas
    '7-Eleven': ('Expenses:Estate:WilliamWest:Transportation:Fuel', ''),
    '7-11': ('Expenses:Estate:WilliamWest:Transportation:Fuel', ''),
    'BP': ('Expenses:Estate:WilliamWest:Transportation:Fuel', ''),
    'Sunoco': ('Expenses:Estate:WilliamWest:Transportation:Fuel', ''),
    'Wawa': ('Expenses:Estate:WilliamWest:Transportation:Fuel', ''),
    'Pilot': ('Expenses:Estate:WilliamWest:Transportation:Fuel', ''),
    'Raceway': ('Expenses:Estate:WilliamWest:Transportation:Fuel', ''),
    'Kroger Fuel': ('Expenses:Estate:WilliamWest:Transportation:Fuel', ''),
    'Mr Fuel': ('Expenses:Estate:WilliamWest:Transportation:Fuel', ''),
    
    # Hotels/Lodging
    'Holiday Inn': ('Expenses:Estate:WilliamWest:Transportation:Lodging', ''),
    'Ccihotel': ('Expenses:Estate:WilliamWest:Transportation:Lodging', ''),
    
    # Auto Parts/Repairs
    'O\'Reilly': ('Expenses:Estate:WilliamWest:Transportation:AutoParts', ''),
    'McKenzie\'s Auto': ('Expenses:Estate:WilliamWest:Transportation:AutoRepair', ''),
    # PERSONAL VEHICLE REPAIRS (flagged as problematic personal use / self-dealing)
    'Ray Skillman': ('Expenses:Estate:WilliamWest:AdministratorPersonalUse:VehicleRepairs', '#PROBLEMATIC #PERSONAL_USE #SELF_DEALING #NO_APPROVAL'),
    'Hometown Transmission': ('Expenses:Estate:WilliamWest:AdministratorPersonalUse:VehicleRepairs', '#PROBLEMATIC #PERSONAL_USE #SELF_DEALING #NO_APPROVAL'),
    'Northern Tool': ('Expenses:Estate:WilliamWest:Transportation:Equipment', ''),
    
    # Other
    'U-Haul': ('Expenses:Estate:WilliamWest:Transportation:Rental', ''),
    'Charles Russell': ('Expenses:Estate:WilliamWest:Other:CharlesRussell', '#PAYMENT_TO_RUSSELL'),
    'Sam Segar': ('Expenses:Estate:WilliamWest:Professional:Realtor', ''),
    'Charles Ngowakl': ('Expenses:Estate:WilliamWest:Other:Unknown', ''),
    'Ulises Ostorga': ('Expenses:Estate:WilliamWest:Other:Unknown', ''),
    'Magic Construction': ('Expenses:Estate:WilliamWest:Maintenance:Contractor', ''),
}

def sanitize_description(desc):
    """Clean up description for beancount format"""
    if not desc or desc == 'Payee':
        return ''
    # Remove extra spaces, quotes
    desc = re.sub(r'\s+', ' ', desc.strip())
    # Escape quotes
    desc = desc.replace('"', '\\"')
    return desc

def get_account_and_tags(payee, description):
    """Map payee to beancount account and tags"""
    # Check for exact matches first
    for key, (account, tags) in PAYEE_ACCOUNTS.items():
        if key.lower() in payee.lower() or (description and key.lower() in description.lower()):
            return account, tags
    
    # Default account for unknown payees
    return 'Expenses:Estate:WilliamWest:Other:Uncategorized', ''

def is_problematic(payee, description):
    """Check if transaction is flagged as problematic"""
    combined = f"{payee} {description}".lower()
    
    # EXCLUDE Timothy A. West (son's legitimate labor)
    for name in LEGITIMATE_LABOR:
        if name.lower() in combined:
            return False
    
    # Check problematic categories
    for category, names in PROBLEMATIC_PAYEES.items():
        for name in names:
            if name.lower() in combined:
                return True
    return False

def format_beancount_entry(date, payee, description, deposit, withdrawal, check_number):
    """Format a single transaction in beancount syntax"""
    # Parse amounts
    deposit_amt = Decimal(deposit.replace(',', '')) if deposit else Decimal('0')
    withdrawal_amt = Decimal(withdrawal.replace(',', '')) if withdrawal else Decimal('0')
    
    # Determine transaction type and accounts
    if deposit_amt > 0:
        # Income transaction
        account, tags = get_account_and_tags(payee, description)
        if 'Income:' in account:
            posting_account = account
        else:
            posting_account = 'Income:Estate:WilliamWest:Other'
        
        desc = sanitize_description(description if description != 'Payee' else payee)
        if not desc:
            desc = f"Deposit from {payee}"
        
        entry = f'{date} * "{desc}"\n'
        if tags:
            entry += f'  {tags}\n'
        entry += f'  Assets:Estate:WilliamWest:NavyFederalChecking    {deposit_amt:.2f} USD\n'
        entry += f'  {posting_account}\n'
        
    elif withdrawal_amt > 0:
        # Expense transaction
        account, tags = get_account_and_tags(payee, description)
        
        desc = sanitize_description(description if description != 'Payee' else payee)
        if not desc:
            desc = f"Payment to {payee}"
        
        # Add check number if present
        if check_number and check_number != '0':
            desc = f"Check {check_number} - {desc}"
        
        entry = f'{date} * "{desc}"\n'
        if tags:
            entry += f'  {tags}\n'
        
        # Add REVIEW flag for problematic transactions
        if is_problematic(payee, description):
            entry = entry.replace('* "', '! "')  # Change from * to ! for REVIEW
        
        entry += f'  {account}    {withdrawal_amt:.2f} USD\n'
        entry += f'  Assets:Estate:WilliamWest:NavyFederalChecking\n'
    
    else:
        # Zero amount or error
        return None
    
    return entry

def convert_csv_to_beancount():
    """Main conversion function"""
    print("=" * 80)
    print("TIMOTHY WEST ESTATE TRANSACTIONS - CSV TO BEANCOUNT CONVERSION")
    print("=" * 80)
    
    entries = []
    stats = {
        'total': 0,
        'deposits': 0,
        'withdrawals': 0,
        'problematic': 0,
        'deposit_total': Decimal('0'),
        'withdrawal_total': Decimal('0')
    }
    
    # Header
    header = '''
; ============================================================================
; TIMOTHY WEST ESTATE ADMINISTRATION - WILLIAM WEST ESTATE
; ============================================================================
; Source: Timothy West Estate Accounting - AllTransactionsFixedUp.csv
; Conversion Date: 2025-11-18
; Converted By: Estate Analysis System for Charles Russell
;
; IMPORTANT: This file contains transactions from Timothy West's administration
; of the William West estate. Many transactions are flagged as PROBLEMATIC due to:
; - Self-dealing (Timothy West paying himself without approval)
; - Conflict of interest (payments to family members Shelby West, Alan White)
; - Excessive charges (John Moore grass cutting)
;
; NOTE: Timothy A. West and Timothy Alan West are the ADMINISTRATOR'S SON who
; performed LEGITIMATE property maintenance labor. These transactions are NOT
; flagged as problematic ($2,060.00 in 7 payments).
;
; Transactions marked with ! instead of * require REVIEW
; Tags: #PROBLEMATIC #SELF_DEALING #CONFLICT_OF_INTEREST #EXCESSIVE_CHARGE #NO_APPROVAL
;
; Total Problematic Amount: $40,727.34
; - Timothy West administrator self-payments: $27,095.15
; - John Moore excessive charges: $4,130.00
; - Shelby West conflict payments: $4,240.00
; - Alan White brother payments: $860.00
; - Personal vehicle repairs (Ray Skillman / Hometown Transmission): $4,402.19
; (EXCLUDES Timothy A. West legitimate labor: $2,060.00)
; ============================================================================

option "title" "Timothy West Estate Administration - William West"
option "operating_currency" "USD"

; Opening balance (derived from transactions)
2018-12-13 open Assets:Estate:WilliamWest:NavyFederalChecking USD

; Income accounts
2018-12-13 open Income:Estate:WilliamWest:RentalIncome:109PennsylvaniaAve USD
2018-12-13 open Income:Estate:WilliamWest:RentalIncome:1613ClarkAve USD
2018-12-13 open Income:Estate:WilliamWest:RentalIncome:5052SouthernBlvd USD
2018-12-13 open Income:Estate:WilliamWest:RentalIncome:4314MountainleafCourt USD
2018-12-13 open Income:Estate:WilliamWest:RentalIncome:Other USD
2018-12-13 open Income:Estate:WilliamWest:Interest USD
2018-12-13 open Income:Estate:WilliamWest:Other USD

; Expense accounts
2018-12-13 open Expenses:Estate:WilliamWest:Utilities:Electric USD
2018-12-13 open Expenses:Estate:WilliamWest:Utilities:Gas USD
2018-12-13 open Expenses:Estate:WilliamWest:Utilities:Water USD
2018-12-13 open Expenses:Estate:WilliamWest:Utilities:Sewage USD
2018-12-13 open Expenses:Estate:WilliamWest:Utilities:Trash USD
2018-12-13 open Expenses:Estate:WilliamWest:Insurance:Property USD
2018-12-13 open Expenses:Estate:WilliamWest:Insurance:Bond USD
2018-12-13 open Expenses:Estate:WilliamWest:PropertyTaxes:VirginiaBeach USD
2018-12-13 open Expenses:Estate:WilliamWest:PropertyTaxes:Ohio USD
2018-12-13 open Expenses:Estate:WilliamWest:Storage:EstateInventory USD
2018-12-13 open Expenses:Estate:WilliamWest:Professional:CommissionerFees USD
2018-12-13 open Expenses:Estate:WilliamWest:Professional:Legal USD
2018-12-13 open Expenses:Estate:WilliamWest:Professional:Realtor USD
2018-12-13 open Expenses:Estate:WilliamWest:Maintenance:Supplies USD
2018-12-13 open Expenses:Estate:WilliamWest:Maintenance:HVAC USD
2018-12-13 open Expenses:Estate:WilliamWest:Maintenance:GarageDoor USD
2018-12-13 open Expenses:Estate:WilliamWest:Maintenance:Plumbing USD
2018-12-13 open Expenses:Estate:WilliamWest:Maintenance:Roofing USD
2018-12-13 open Expenses:Estate:WilliamWest:Maintenance:Paving USD
2018-12-13 open Expenses:Estate:WilliamWest:Maintenance:Fencing USD
2018-12-13 open Expenses:Estate:WilliamWest:Maintenance:Contractor USD
2018-12-13 open Expenses:Estate:WilliamWest:Maintenance:GrassCutting USD
2018-12-13 open Expenses:Estate:WilliamWest:Maintenance:Labor:TimothyAWest USD
2018-12-13 open Expenses:Estate:WilliamWest:Office:Supplies USD
2018-12-13 open Expenses:Estate:WilliamWest:Office:Postage USD
2018-12-13 open Expenses:Estate:WilliamWest:Transportation:Fuel USD
2018-12-13 open Expenses:Estate:WilliamWest:Transportation:Lodging USD
2018-12-13 open Expenses:Estate:WilliamWest:Transportation:AutoParts USD
2018-12-13 open Expenses:Estate:WilliamWest:Transportation:AutoRepair USD
2018-12-13 open Expenses:Estate:WilliamWest:Transportation:Equipment USD
2018-12-13 open Expenses:Estate:WilliamWest:Transportation:Rental USD

; Personal use / flagged accounts (administrator personal benefit)
2018-12-13 open Expenses:Estate:WilliamWest:AdministratorPersonalUse:VehicleRepairs USD

; FLAGGED ACCOUNTS - Problematic Transactions
2018-12-13 open Expenses:Estate:WilliamWest:AdministratorFees:TimothyWest USD
2018-12-13 open Expenses:Estate:WilliamWest:AdministratorFees:ShelbyWest USD
2018-12-13 open Expenses:Estate:WilliamWest:Other:AlanWhite USD
2018-12-13 open Expenses:Estate:WilliamWest:Other:CharlesRussell USD
2018-12-13 open Expenses:Estate:WilliamWest:Other:Unknown USD
2018-12-13 open Expenses:Estate:WilliamWest:Other:Uncategorized USD

; ============================================================================
; TRANSACTIONS BEGIN
; ============================================================================

'''
    
    # Read CSV and convert
    with open(CSV_INPUT, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            date_str = row['date']
            check_num = row['check_number']
            description = row['description']
            deposit = row['deposit']
            withdrawal = row['withdrawal']
            payee = row['payee']
            
            # Skip empty rows
            if not date_str:
                continue
            
            # Parse date
            try:
                date_obj = datetime.strptime(date_str, '%Y-%m-%d')
                date_formatted = date_obj.strftime('%Y-%m-%d')
            except:
                print(f"WARNING: Invalid date format: {date_str}")
                continue
            
            # Convert to beancount entry
            entry = format_beancount_entry(date_formatted, payee, description, deposit, withdrawal, check_num)
            
            if entry:
                entries.append(entry)
                stats['total'] += 1
                
                if deposit:
                    stats['deposits'] += 1
                    stats['deposit_total'] += Decimal(deposit.replace(',', ''))
                if withdrawal:
                    stats['withdrawals'] += 1
                    stats['withdrawal_total'] += Decimal(withdrawal.replace(',', ''))
                
                if is_problematic(payee, description):
                    stats['problematic'] += 1
    
    # Write to output file
    with open(BEANCOUNT_OUTPUT, 'w', encoding='utf-8') as f:
        f.write(header)
        f.write('\n'.join(entries))
        
        # Add closing summary
        f.write('\n\n; ============================================================================\n')
        f.write('; CONVERSION SUMMARY\n')
        f.write('; ============================================================================\n')
        f.write(f'; Total Transactions: {stats["total"]}\n')
        f.write(f'; Deposits: {stats["deposits"]} = ${stats["deposit_total"]:,.2f}\n')
        f.write(f'; Withdrawals: {stats["withdrawals"]} = ${stats["withdrawal_total"]:,.2f}\n')
        f.write(f'; FLAGGED FOR REVIEW: {stats["problematic"]} transactions\n')
        f.write(f';\n')
        f.write(f'; Net Flow: ${(stats["deposit_total"] - stats["withdrawal_total"]):,.2f}\n')
        f.write('; ============================================================================\n')
    
    # Print summary
    print(f"\n✓ Conversion Complete!")
    print(f"\nStatistics:")
    print(f"  Total Transactions: {stats['total']}")
    print(f"  Deposits: {stats['deposits']} = ${stats['deposit_total']:,.2f}")
    print(f"  Withdrawals: {stats['withdrawals']} = ${stats['withdrawal_total']:,.2f}")
    print(f"  FLAGGED FOR REVIEW: {stats['problematic']} transactions")
    print(f"\nNet Flow: ${(stats['deposit_total'] - stats['withdrawal_total']):,.2f}")
    print(f"\nOutput: {BEANCOUNT_OUTPUT}")
    print("=" * 80)

if __name__ == '__main__':
    convert_csv_to_beancount()
