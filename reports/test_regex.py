import re

# Read file
with open('ADMINISTRATIVE-WORK-LOG.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Test patterns first
test1 = re.findall(r'\d+ hours, \$\d+\.\d+ mileage', content)
test2 = re.findall(r'\d+ hours\)', content)

print(f"Found {len(test1)} entries with mileage pattern")
print(f"Found {len(test2)} entries without mileage pattern")
print(f"\nFirst few with mileage: {test1[:3]}")
print(f"First few without mileage: {test2[:3]}")
