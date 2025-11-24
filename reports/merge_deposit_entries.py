#!/usr/bin/env python3
"""Merge deposit entries into ADMINISTRATIVE-WORK-LOG.md chronologically."""

import re
from datetime import datetime

def parse_existing_entries(content):
    """Extract all existing entries with dates from the work log."""
    # Match entries like "### 2012-10-08 - " or "### Date: 2012-10-08"
    pattern = r'###\s+(?:Date:\s+)?(\d{4}-\d{2}-\d{2})\s+-\s+.*?(?=###\s+(?:Date:\s+)?\d{4}-\d{2}-\d{2}|##\s+[A-Z]|\Z)'
    entries = []
    
    for match in re.finditer(pattern, content, re.DOTALL):
        date_str = match.group(1)
        entry_text = match.group(0)
        entries.append({
            'date': datetime.strptime(date_str, '%Y-%m-%d'),
            'text': entry_text.rstrip()
        })
    
    return entries

def parse_deposit_entries(content):
    """Extract deposit entries from DEPOSIT-ENTRIES.md."""
    # Skip to the "## Entries" section
    entries_section = content.split('## Entries')[1] if '## Entries' in content else content
    
    pattern = r'###\s+(\d{4}-\d{2}-\d{2})\s+-\s+.*?(?=###\s+\d{4}-\d{2}-\d{2}|\Z)'
    entries = []
    
    for match in re.finditer(pattern, entries_section, re.DOTALL):
        date_str = match.group(1)
        entry_text = match.group(0)
        entries.append({
            'date': datetime.strptime(date_str, '%Y-%m-%d'),
            'text': entry_text.rstrip()
        })
    
    return entries

def merge_entries(existing, new):
    """Merge and sort all entries by date."""
    all_entries = existing + new
    all_entries.sort(key=lambda x: x['date'])
    return all_entries

def update_work_log():
    """Update ADMINISTRATIVE-WORK-LOG.md with merged entries."""
    
    # Read existing work log
    with open('ADMINISTRATIVE-WORK-LOG.md', 'r', encoding='utf-8') as f:
        original_content = f.read()
    
    # Read deposit entries
    with open('DEPOSIT-ENTRIES.md', 'r', encoding='utf-8') as f:
        deposit_content = f.read()
    
    # Find the start of the chronological entries section
    entries_start_pattern = r'(## DETAILED CHRONOLOGICAL LOG\s+)'
    match = re.search(entries_start_pattern, original_content)
    
    if not match:
        print("ERROR: Could not find 'DETAILED CHRONOLOGICAL LOG' section")
        return False
    
    header_end = match.end()
    
    # Split content: before entries, entries, after entries
    before_entries = original_content[:header_end]
    
    # Find where entries end (look for next ## heading or Compensation Structure)
    rest_of_content = original_content[header_end:]
    entries_end_pattern = r'\n(##\s+(?!#))'  # Next ## heading (not ###)
    end_match = re.search(entries_end_pattern, rest_of_content)
    
    if end_match:
        after_entries = rest_of_content[end_match.start():]
        entries_section = rest_of_content[:end_match.start()]
    else:
        after_entries = ''
        entries_section = rest_of_content
    
    # Parse existing entries
    existing_entries = parse_existing_entries(entries_section)
    print(f"Found {len(existing_entries)} existing entries")
    
    # Parse deposit entries
    deposit_entries = parse_deposit_entries(deposit_content)
    print(f"Found {len(deposit_entries)} deposit entries")
    
    # Merge and sort
    merged_entries = merge_entries(existing_entries, deposit_entries)
    print(f"Total merged entries: {len(merged_entries)}")
    
    # Rebuild entries section
    new_entries_text = '\n\n'.join(entry['text'] for entry in merged_entries)
    
    # Rebuild full content
    new_content = before_entries + new_entries_text + '\n\n' + after_entries
    
    # Calculate new totals
    # Extract all (Time: X hours / Amount: $Y, Mileage: $Z) patterns
    time_pattern = r'\(Time: ([\d.]+) hours? / Amount: \$([\d,]+\.?\d*)'
    mileage_pattern = r'Mileage: \$([\d,]+\.?\d*)\)'
    
    total_hours = 0
    total_time_amount = 0
    total_mileage = 0
    
    for entry in merged_entries:
        time_matches = re.findall(time_pattern, entry['text'])
        for hours_str, amount_str in time_matches:
            total_hours += float(hours_str)
            total_time_amount += float(amount_str.replace(',', ''))
        
        mileage_matches = re.findall(mileage_pattern, entry['text'])
        for mileage_str in mileage_matches:
            total_mileage += float(mileage_str.replace(',', ''))
    
    grand_total = total_time_amount + total_mileage
    
    print(f"\nNEW TOTALS:")
    print(f"  Total Hours: {total_hours}")
    print(f"  Total Time Compensation: ${total_time_amount:,.2f}")
    print(f"  Total Mileage Compensation: ${total_mileage:,.2f}")
    print(f"  GRAND TOTAL: ${grand_total:,.2f}")
    
    # Update Executive Summary section
    summary_pattern = r'(##\s+Executive Summary.*?)(- \*\*Total Hours:\*\* [\d.,]+ hours.*?- \*\*Total Compensation:\*\* \$[\d.,]+)'
    
    new_summary_text = f'''- **Total Hours:** {total_hours:,.1f} hours
- **Total Time Compensation:** ${total_time_amount:,.2f}
- **Total Mileage Compensation:** ${total_mileage:,.2f} (mileage reimbursement)
- **Total Compensation:** ${grand_total:,.2f}'''
    
    new_content = re.sub(
        summary_pattern,
        r'\1' + new_summary_text,
        new_content,
        flags=re.DOTALL
    )
    
    # Update Conclusion section totals
    conclusion_pattern = r'(total of \*\*)\$[\d.,]+(\*\* in administrative compensation)'
    new_content = re.sub(
        conclusion_pattern,
        rf'\1${grand_total:,.2f}\2',
        new_content
    )
    
    # Write updated file
    with open('ADMINISTRATIVE-WORK-LOG.md', 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"\n✓ Successfully merged {len(deposit_entries)} deposit entries into ADMINISTRATIVE-WORK-LOG.md")
    print(f"✓ Total entries now: {len(merged_entries)}")
    
    return True

if __name__ == "__main__":
    update_work_log()
