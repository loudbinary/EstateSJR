#!/usr/bin/env python3
"""
Convert ADMINISTRATIVE-WORK-LOG.md hours notation from:
  (60 hours) -> (Time: 1.0 hours / Amount: $60)
  (30 hours, $5.60 mileage) -> (Time: 0.5 hours / Amount: $30, Mileage: $5.60)

Formula: Dollar amount ÷ 60 = hours worked (flat $60/hour rate)
"""

import re
import sys

def convert_entry(match):
    """Convert hours notation to time/amount format"""
    dollars = int(match.group(1))
    hours = dollars / 60.0
    
    # Check if there's mileage (group 2)
    if len(match.groups()) >= 2 and match.group(2):
        mileage = match.group(2)
        return f"(Time: {hours} hours / Amount: ${dollars}, Mileage: ${mileage})"
    else:
        return f"(Time: {hours} hours / Amount: ${dollars})"

def main():
    filepath = "ADMINISTRATIVE-WORK-LOG.md"
    
    try:
        # Read the file
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Count matches before conversion
        pattern1_count = len(re.findall(r'\((\d+) hours, \$([0-9.]+) mileage\)', content))
        pattern2_count = len(re.findall(r'\((\d+) hours\)', content))
        
        print(f"Found {pattern1_count} entries with mileage")
        print(f"Found {pattern2_count} entries without mileage")
        print(f"Total entries to convert: {pattern1_count + pattern2_count}")
        
        # Pattern 1: (X hours, $Y mileage) - MUST come first to avoid double-processing
        content = re.sub(
            r'\((\d+) hours, \$([0-9.]+) mileage\)',
            convert_entry,
            content
        )
        
        # Pattern 2: (X hours) - process remaining entries
        content = re.sub(
            r'\((\d+) hours\)',
            convert_entry,
            content
        )
        
        # Write back
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"\n✓ Conversion complete! File updated: {filepath}")
        return 0
        
    except Exception as e:
        print(f"✗ Error: {e}", file=sys.stderr)
        return 1

if __name__ == '__main__':
    sys.exit(main())
