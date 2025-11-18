import re

with open('ADMINISTRATIVE-WORK-LOG.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find lines with the old format
old_format_lines = []
for i, line in enumerate(lines[:200], 1):  # Check first 200 lines
    if '(' in line and 'hours' in line and '**2012' in line:
        old_format_lines.append((i, line.strip()))

print("Sample lines with 'hours' notation:")
for line_num, line in old_format_lines[:10]:
    print(f"Line {line_num}: {line[:100]}...")
