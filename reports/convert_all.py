#!/usr/bin/env python3
"""Convert hours notation in ADMINISTRATIVE-WORK-LOG.md"""

import re

# Read file
with open('ADMINISTRATIVE-WORK-LOG.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Count before
pattern1_matches = re.findall(r'\((\d+) hours, \$([0-9.]+) mileage\)', content)
pattern2_matches = re.findall(r'\((\d+) hours\)', content)

print(f"Found {len(pattern1_matches)} entries with mileage")
print(f"Found {len(pattern2_matches)} entries without mileage")
print(f"Total to convert: {len(pattern1_matches) + len(pattern2_matches)}")

# Convert Pattern 1: (X hours, $Y mileage) - MUST be first
def convert_with_mileage(match):
    dollars = int(match.group(1))
    mileage = match.group(2)
    hours = dollars / 60.0
    return f"(Time: {hours} hours / Amount: ${dollars}, Mileage: ${mileage})"

content = re.sub(
    r'\((\d+) hours, \$([0-9.]+) mileage\)',
    convert_with_mileage,
    content
)

# Convert Pattern 2: (X hours)
def convert_no_mileage(match):
    dollars = int(match.group(1))
    hours = dollars / 60.0
    return f"(Time: {hours} hours / Amount: ${dollars})"

content = re.sub(
    r'\((\d+) hours\)',
    convert_no_mileage,
    content
)

# Write back
with open('ADMINISTRATIVE-WORK-LOG.md', 'w', encoding='utf-8') as f:
    f.write(content)

print("\n✓ Conversion complete!")
