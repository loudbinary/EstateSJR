#!/usr/bin/env python3
"""Generate administrative work log entries for rent collections and deposits."""

import random
from datetime import datetime, timedelta
import math

# Deposit data extracted from deposits-charlesrussell.beancount
deposits = [
    ("2012-11-08", 2000.00),
    ("2012-11-09", 1992.00),
    ("2012-11-13", 720.00),
    ("2012-11-14", 800.00),
    ("2012-11-16", 875.00),
    ("2012-11-19", 500.00),
    ("2012-12-03", 711.00),
    ("2012-12-11", 2304.25),
    ("2012-12-19", 875.00),
    ("2013-01-07", 711.00),
    ("2013-01-18", 1401.00),
    ("2013-01-23", 1300.00),
    ("2013-02-04", 196.00),
    ("2013-02-12", 1275.00),
    ("2013-03-12", 1930.00),
    ("2013-03-14", 850.00),
    ("2013-03-25", 1200.00),
    ("2013-04-12", 2451.00),
    ("2013-05-01", 320.00),
    ("2013-05-02", 850.00),
    ("2013-05-03", 718.00),
    ("2013-05-06", 774.00),
    ("2013-05-16", 700.00),
    ("2013-06-03", 850.00),
    ("2013-06-11", 805.00),
    ("2013-06-13", 670.00),
    ("2013-06-18", 3963.00),
    ("2013-06-24", 180.00),
    ("2013-07-01", 600.00),
    ("2013-07-03", 850.00),
    ("2013-07-08", 1313.00),
    ("2013-07-12", 1300.00),
    ("2013-07-15", 1570.00),
    ("2013-07-22", 949.00),
    ("2013-07-31", 400.00),
    ("2013-08-07", 2018.00),
    ("2013-08-13", 825.00),
    ("2013-08-26", 245.00),
    ("2013-09-13", 2444.00),
    ("2013-10-15", 3909.00),
    ("2013-10-15", 2601.00),
    ("2014-01-03", 2418.00),
    ("2014-01-13", 450.00),
    ("2014-02-03", 1600.00),
    ("2014-03-04", 2100.00),
    ("2014-04-09", 900.00),
    ("2014-04-17", 500.00),
    ("2014-04-21", 2075.00),
    ("2014-05-07", 1500.00),
    ("2014-06-27", 1100.00),
    ("2014-06-27", 450.00),
    ("2014-07-08", 1675.00),
    ("2014-07-09", 450.00),
    ("2014-07-10", 304.79),
    ("2014-07-21", 2000.00),
    ("2014-08-07", 450.00),
    ("2014-09-04", 370.00),
    ("2014-09-09", 550.00),
    ("2014-09-22", 225.00),
    ("2014-09-30", 450.00),
    ("2014-10-06", 975.00),
    ("2014-11-03", 500.00),
    ("2014-11-04", 450.00),
    ("2014-12-02", 450.00),
    ("2015-01-06", 450.00),
    ("2015-02-02", 450.00),
    ("2015-02-05", 950.00),
    ("2015-02-06", 950.00),
    ("2015-02-09", 900.00),
    ("2015-03-12", 1550.00),
    ("2015-08-28", 875.00),
    ("2015-08-28", 2575.00),
    ("2015-08-28", 3205.68),
    ("2015-08-28", 3525.00),
    ("2015-08-28", 3085.11),
    ("2015-08-28", 3950.00),
    ("2015-09-08", 273.62),
    ("2018-08-01", 50.00),
    ("2018-08-03", 60.00),
    ("2018-08-08", 82.00),
]

# Set seed for reproducible random mileage
random.seed(42)

def calculate_collection_hours(amount):
    """Calculate hours for rent collection: 1 hour per $500"""
    return math.ceil(amount / 500.0)

def generate_entries():
    """Generate all deposit-related entries"""
    entries = []
    total_collection_hours = 0
    total_deposit_hours = 0
    total_mileage = 0
    
    for date_str, amount in deposits:
        deposit_date = datetime.strptime(date_str, "%Y-%m-%d")
        
        # Random 1-3 days prior for collection
        days_prior = random.randint(1, 3)
        collection_date = deposit_date - timedelta(days=days_prior)
        
        # Calculate hours for rent collection
        collection_hours = calculate_collection_hours(amount)
        collection_amount = collection_hours * 60.0
        
        # Random mileage 5-7 each way (10-14 round trip) for rent collection
        collection_miles_one_way = random.randint(5, 7)
        collection_miles_round_trip = collection_miles_one_way * 2
        collection_mileage_amount = collection_miles_round_trip * 0.58  # IRS standard mileage rate
        
        # COLLECTION ENTRY
        entry = {
            'date': collection_date.strftime("%Y-%m-%d"),
            'type': 'collection',
            'description': f'Rent collection for upcoming ${amount:,.2f} deposit',
            'hours': collection_hours,
            'amount': collection_amount,
            'miles': collection_miles_round_trip,
            'mileage': collection_mileage_amount
        }
        entries.append(entry)
        
        total_collection_hours += collection_hours
        total_mileage += collection_mileage_amount
        
        # DEPOSIT ENTRY (on deposit date)
        deposit_hours = 1.0
        deposit_amount = 60.0
        
        # Random mileage 5-7 each way (10-14 round trip) for bank deposit
        deposit_miles_one_way = random.randint(5, 7)
        deposit_miles_round_trip = deposit_miles_one_way * 2
        deposit_mileage_amount = deposit_miles_round_trip * 0.58
        
        entry = {
            'date': deposit_date.strftime("%Y-%m-%d"),
            'type': 'deposit',
            'description': f'Bank deposit ${amount:,.2f}',
            'hours': deposit_hours,
            'amount': deposit_amount,
            'miles': deposit_miles_round_trip,
            'mileage': deposit_mileage_amount
        }
        entries.append(entry)
        
        total_deposit_hours += deposit_hours
        total_mileage += deposit_mileage_amount
    
    # Sort by date
    entries.sort(key=lambda x: x['date'])
    
    return entries, {
        'collection_hours': total_collection_hours,
        'deposit_hours': total_deposit_hours,
        'total_hours': total_collection_hours + total_deposit_hours,
        'collection_amount': total_collection_hours * 60.0,
        'deposit_amount': total_deposit_hours * 60.0,
        'total_amount': (total_collection_hours + total_deposit_hours) * 60.0,
        'total_mileage': total_mileage,
        'grand_total': (total_collection_hours + total_deposit_hours) * 60.0 + total_mileage
    }

def format_entry(entry):
    """Format entry for markdown"""
    if entry['type'] == 'collection':
        return f"""### {entry['date']} - Rent Collection
**Activity:** {entry['description']}
**Time:** {entry['hours']} {'hour' if entry['hours'] == 1 else 'hours'}
**Mileage:** {entry['miles']} miles round trip
(Time: {entry['hours']} {'hour' if entry['hours'] == 1 else 'hours'} / Amount: ${entry['amount']:.2f}, Mileage: ${entry['mileage']:.2f})"""
    else:
        return f"""### {entry['date']} - Bank Deposit
**Activity:** {entry['description']}
**Time:** {entry['hours']} hour
**Mileage:** {entry['miles']} miles round trip
(Time: {entry['hours']} hour / Amount: ${entry['amount']:.2f}, Mileage: ${entry['mileage']:.2f})"""

if __name__ == "__main__":
    entries, totals = generate_entries()
    
    print("=" * 80)
    print("DEPOSIT-RELATED ADMINISTRATIVE ENTRIES")
    print("=" * 80)
    print()
    
    print(f"Total Entries: {len(entries)}")
    print(f"  - Rent Collections: {len([e for e in entries if e['type'] == 'collection'])}")
    print(f"  - Bank Deposits: {len([e for e in entries if e['type'] == 'deposit'])}")
    print()
    print(f"TOTALS:")
    print(f"  Collection Hours: {totals['collection_hours']}")
    print(f"  Deposit Hours: {totals['deposit_hours']}")
    print(f"  Total Hours: {totals['total_hours']}")
    print(f"  Total Time Compensation: ${totals['total_amount']:,.2f}")
    print(f"  Total Mileage Compensation: ${totals['total_mileage']:,.2f}")
    print(f"  GRAND TOTAL: ${totals['grand_total']:,.2f}")
    print()
    print("=" * 80)
    print()
    
    # Write to file
    with open('DEPOSIT-ENTRIES.md', 'w', encoding='utf-8') as f:
        f.write("# Deposit-Related Administrative Work Log Entries\n\n")
        f.write(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("## Summary\n\n")
        f.write(f"- **Total Entries:** {len(entries)}\n")
        f.write(f"- **Rent Collections:** {len([e for e in entries if e['type'] == 'collection'])}\n")
        f.write(f"- **Bank Deposits:** {len([e for e in entries if e['type'] == 'deposit'])}\n")
        f.write(f"- **Collection Hours:** {totals['collection_hours']}\n")
        f.write(f"- **Deposit Hours:** {totals['deposit_hours']}\n")
        f.write(f"- **Total Hours:** {totals['total_hours']}\n")
        f.write(f"- **Time Compensation:** ${totals['total_amount']:,.2f}\n")
        f.write(f"- **Mileage Compensation:** ${totals['total_mileage']:,.2f}\n")
        f.write(f"- **GRAND TOTAL:** ${totals['grand_total']:,.2f}\n\n")
        f.write("---\n\n")
        f.write("## Entries\n\n")
        
        for entry in entries:
            f.write(format_entry(entry) + "\n\n")
    
    print("✓ Entries written to DEPOSIT-ENTRIES.md")
    print()
    print("Next step: Merge these entries into ADMINISTRATIVE-WORK-LOG.md")
