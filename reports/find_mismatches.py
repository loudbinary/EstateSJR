#!/usr/bin/env python3
"""Find mismatches between hours and amounts"""

import re

with open('ADMINISTRATIVE-WORK-LOG.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find entries where amount != hours × 60
pattern = r'\(Time: ([0-9.]+) hours / Amount: \$(\d+)'

mismatches = []
for i, line in enumerate(lines, 1):
    match = re.search(pattern, line)
    if match:
        hours = float(match.group(1))
        amount = int(match.group(2))
        expected_amount = hours * 60
        if abs(amount - expected_amount) > 0.01:
            mismatches.append((i, hours, amount, expected_amount, line.strip()[:100]))

print(f"Found {len(mismatches)} mismatches:\n")
for line_num, hours, actual, expected, text in mismatches[:20]:
    print(f"Line {line_num}:")
    print(f"  Hours: {hours}, Amount: ${actual}, Expected: ${expected:.2f}")
    print(f"  {text}...")
    print()
