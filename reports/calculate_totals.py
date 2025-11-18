#!/usr/bin/env python3
"""Calculate total hours and compensation from ADMINISTRATIVE-WORK-LOG.md"""

import re

# Read the file
with open('ADMINISTRATIVE-WORK-LOG.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Find all entries with pattern: (Time: X hours / Amount: $Y, ...)
# Pattern matches both with and without mileage, handles commas in amounts
pattern = r'\(Time: ([0-9.]+) hours / Amount: \$([0-9,]+)'

matches = re.findall(pattern, content)

print(f"Found {len(matches)} time entries")

# Calculate totals (remove commas from amounts before converting)
total_hours = sum(float(hours) for hours, _ in matches)
total_amount = sum(int(amount.replace(',', '')) for _, amount in matches)

print(f"\n=== TOTALS ===")
print(f"Total Hours: {total_hours:.2f} hours")
print(f"Total Amount: ${total_amount:,.2f}")
print(f"\nVerification: {total_hours:.2f} hours × $60/hr = ${total_hours * 60:,.2f}")
print(f"Match: {total_amount == total_hours * 60}")

# Also find and sum all mileage costs
mileage_pattern = r'Mileage: \$([0-9.]+)\)'
mileage_matches = re.findall(mileage_pattern, content)

total_mileage = sum(float(m) for m in mileage_matches)

print(f"\n=== MILEAGE ===")
print(f"Total Mileage Cost: ${total_mileage:,.2f}")
print(f"Number of trips with mileage: {len(mileage_matches)}")

print(f"\n=== GRAND TOTAL ===")
print(f"Time Compensation: ${total_amount:,.2f}")
print(f"Mileage Reimbursement: ${total_mileage:,.2f}")
print(f"Total Owed: ${total_amount + total_mileage:,.2f}")
