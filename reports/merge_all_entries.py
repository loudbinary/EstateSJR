#!/usr/bin/env python3
"""Merge original 181 entries with 160 deposit entries chronologically."""

import re
from datetime import datetime

def parse_standard_entries(content):
    """Extract ### format entries."""
    pattern = r'###\s+(\d{4}-\d{2}-\d{2})\s+-\s+.*?(?=###\s+\d{4}-\d{2}-\d{2}|##\s+[A-Z]|\Z)'
    entries = []
    
    for match in re.finditer(pattern, content, re.DOTALL):
        date_str = match.group(1)
        entry_text = match.group(0)
        entries.append({
            'date': datetime.strptime(date_str, '%Y-%m-%d'),
            'text': entry_text.rstrip()
        })
    
    return entries

def parse_original_entries(content):
    """Extract original bullet-style entries."""
    entries = []
    
    # Match bullet entries like: - **2012-10-08** (Time: 1.0 hour / Amount: $60...): Description
    pattern = r'^\s*-\s+\*\*(\d{4}-\d{2}-\d{2})\*\*\s+\(Time:.*?\):.*?$'
    
    for match in re.finditer(pattern, content, re.MULTILINE):
        date_str = match.group(1)
        entry_line = match.group(0)
        
        # Convert to ### format
        # Extract time/amount info and description
        parts = entry_line.split('): ', 1)
        if len(parts) == 2:
            time_info = parts[0].replace('- **' + date_str + '** ', '')
            description = parts[1]
            
            # Extract individual components
            time_match = re.search(r'Time: ([\d.]+) hours?', time_info)
            amount_match = re.search(r'Amount: \$([\d,]+)', time_info)
            mileage_match = re.search(r'Mileage: \$([\d.]+)', time_info)
            
            if time_match and amount_match:
                hours = time_match.group(1)
                amount = amount_match.group(1)
                mileage = mileage_match.group(1) if mileage_match else None
                
                # Build new format entry
                new_entry = f"### {date_str} - Administrative Work\n"
                new_entry += f"**Activity:** {description}\n"
                new_entry += f"**Time:** {hours} {'hour' if hours == '1.0' or hours == '1' else 'hours'}\n"
                
                if mileage:
                    new_entry += f"(Time: {hours} {'hour' if hours == '1.0' or hours == '1' else 'hours'} / Amount: ${amount}, Mileage: ${mileage})"
                else:
                    new_entry += f"(Time: {hours} {'hour' if hours == '1.0' or hours == '1' else 'hours'} / Amount: ${amount})"
                
                entries.append({
                    'date': datetime.strptime(date_str, '%Y-%m-%d'),
                    'text': new_entry
                })
    
    return entries

def parse_deposit_entries(content):
    """Extract deposit entries (### format)."""
    entries = []
    pattern = r'###\s+(\d{4}-\d{2}-\d{2})\s+-\s+.*?(?=###\s+\d{4}-\d{2}-\d{2}|##\s+[A-Z]|\Z)'
    
    for match in re.finditer(pattern, content, re.DOTALL):
        date_str = match.group(1)
        entry_text = match.group(0)
        entries.append({
            'date': datetime.strptime(date_str, '%Y-%m-%d'),
            'text': entry_text.rstrip()
        })
    
    return entries

def main():
    # Read original work log (181 entries)
    with open('ADMINISTRATIVE-WORK-LOG-WITH-ORIGINAL.md', 'r', encoding='utf-8') as f:
        original_content = f.read()
    
    # Read deposit entries
    with open('DEPOSIT-ENTRIES.md', 'r', encoding='utf-8') as f:
        deposit_content = f.read()
    
    # Read Timothy West email entries
    with open('TIMOTHY-WEST-EMAIL-ENTRIES.md', 'r', encoding='utf-8') as f:
        timothy_content = f.read()
    
    # Read new email entries if exists
    new_email_entries = []
    try:
        with open('NEW-EMAIL-ENTRIES.md', 'r', encoding='utf-8') as f:
            new_email_content = f.read()
            new_email_section = new_email_content.split('## Entries')[1] if '## Entries' in new_email_content else new_email_content
            new_email_entries = parse_standard_entries(new_email_section)
            print(f"Found {len(new_email_entries)} new email entries")
    except FileNotFoundError:
        print("No NEW-EMAIL-ENTRIES.md found, skipping")
    
    # Extract original entries
    original_entries = parse_original_entries(original_content)
    print(f"Found {len(original_entries)} original entries")
    
    # Extract deposit entries
    deposit_section = deposit_content.split('## Entries')[1] if '## Entries' in deposit_content else deposit_content
    deposit_entries = parse_standard_entries(deposit_section)
    print(f"Found {len(deposit_entries)} deposit entries")
    
    # Extract Timothy West email entries
    timothy_section = timothy_content.split('## Entries')[1] if '## Entries' in timothy_content else timothy_content
    timothy_entries = parse_standard_entries(timothy_section)
    print(f"Found {len(timothy_entries)} Timothy West email entries")
    
    # Merge and sort
    all_entries = original_entries + deposit_entries + timothy_entries + new_email_entries
    all_entries.sort(key=lambda x: x['date'])
    print(f"Total merged: {len(all_entries)} entries")
    
    # Find the section boundaries in original
    header_match = re.search(r'(## DETAILED CHRONOLOGICAL LOG\s+)', original_content)
    if not header_match:
        print("ERROR: Could not find DETAILED CHRONOLOGICAL LOG section")
        return
    
    header_end = header_match.end()
    before_entries = original_content[:header_end]
    
    # Find where entries end
    rest = original_content[header_end:]
    end_match = re.search(r'\n(##\s+[A-Z])', rest)
    
    if end_match:
        after_entries = rest[end_match.start():]
    else:
        after_entries = ''
    
    # Build new entries section
    new_entries_text = '\n\n'.join(entry['text'] for entry in all_entries)
    
    # Rebuild file
    new_content = before_entries + new_entries_text + '\n\n' + after_entries
    
    # Calculate totals
    time_pattern = r'\(Time: ([\d.]+) hours? / Amount: \$([\d,]+\.?\d*)'
    mileage_pattern = r'Mileage: \$([\d,]+\.?\d*)\)'
    
    total_hours = 0
    total_time_amount = 0
    total_mileage = 0
    
    for entry in all_entries:
        time_matches = re.findall(time_pattern, entry['text'])
        for hours_str, amount_str in time_matches:
            total_hours += float(hours_str)
            total_time_amount += float(amount_str.replace(',', ''))
        
        mileage_matches = re.findall(mileage_pattern, entry['text'])
        for mileage_str in mileage_matches:
            total_mileage += float(mileage_str.replace(',', ''))
    
    grand_total = total_time_amount + total_mileage
    
    print(f"\nNEW TOTALS:")
    print(f"  Total Hours: {total_hours:,.1f}")
    print(f"  Time Compensation: ${total_time_amount:,.2f}")
    print(f"  Mileage Compensation: ${total_mileage:,.2f}")
    print(f"  GRAND TOTAL: ${grand_total:,.2f}")
    
    # Update Executive Summary
    summary_pattern = r'(##\s+EXECUTIVE SUMMARY.*?)(- \*\*Total Hours:\*\*.*?- \*\*Total Compensation:\*\* \$[\d.,]+)'
    
    new_summary_text = f'''- **Total Hours:** {total_hours:,.1f} hours
- **Total Time Compensation:** ${total_time_amount:,.2f}
- **Total Mileage Compensation:** ${total_mileage:,.2f}
- **Total Compensation:** ${grand_total:,.2f}'''
    
    new_content = re.sub(
        summary_pattern,
        r'\1' + new_summary_text,
        new_content,
        flags=re.DOTALL
    )
    
    # Update conclusion
    conclusion_pattern = r'(total of \*\*)\$[\d.,]+(\*\* in administrative compensation)'
    new_content = re.sub(conclusion_pattern, rf'\1${grand_total:,.2f}\2', new_content)
    
    # Write merged file
    with open('ADMINISTRATIVE-WORK-LOG.md', 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"\n✓ Successfully merged entries into ADMINISTRATIVE-WORK-LOG.md")
    print(f"  Total entries: {len(all_entries)} ({len(original_entries)} original + {len(deposit_entries)} deposits + {len(timothy_entries)} Timothy West emails + {len(new_email_entries)} new email receipts)")

if __name__ == "__main__":
    main()
