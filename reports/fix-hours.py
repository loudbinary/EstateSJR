import re

# Read the file
with open("ADMINISTRATIVE-WORK-LOG.md", "r", encoding="utf-8") as f:
    content = f.read()

# Function to convert hours to time/amount format
def convert_hours(match):
    dollars = int(match.group(1))
    hours = dollars / 60.0
    if match.group(2):  # Has mileage
        mileage = match.group(2)
        return f"(Time: {hours} hours / Amount: ${dollars}, Mileage: ${mileage})"
    else:  # No mileage
        return f"(Time: {hours} hours / Amount: ${dollars})"

# Pattern 1: (X hours, $Y mileage) - must come first
content = re.sub(r'\((\d+) hours, \$([0-9.]+) mileage\)', 
                 lambda m: convert_hours(m), 
                 content)

# Pattern 2: (X hours)
content = re.sub(r'\((\d+) hours\)', 
                 lambda m: convert_hours(re.match(r'(\d+)', m.group(1))),
                 content)

# Write back
with open("ADMINISTRATIVE-WORK-LOG.md", "w", encoding="utf-8", newline="") as f:
    f.write(content)

print("Conversion complete!")
