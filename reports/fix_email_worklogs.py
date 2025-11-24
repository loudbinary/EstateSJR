#!/usr/bin/env python3
"""Fix email worklogs: Remove Texas property and recalculate at $60/hr flat rate"""

import re

def fix_all_other_emails():
    """Fix ADMINISTRATION-WORKLOG-ALL-OTHER-EMAILS.md"""
    
    with open('ADMINISTRATION-WORKLOG-ALL-OTHER-EMAILS.md', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find the Texas property email section (Email #2)
    # It starts at "### Email #2: TaxEase" and ends before "### Email #3:"
    texas_pattern = r'### Email #2: TaxEase Payment Plan Forwarding.*?(?=### Email #3:)'
    content = re.sub(texas_pattern, '', content, flags=re.DOTALL)
    
    # Remove Texas property analysis section
    texas_analysis = r'### 4\. Texas Property Complexity.*?(?=###|\Z)'
    content = re.sub(texas_analysis, '', content, flags=re.DOTALL)
    
    # Remove Texas property from summary list
    content = re.sub(r'- Texas Parcel.*?\n', '', content)
    
    # Update totals at top
    # Change from 27 emails to 26, and other references to 12 to 11
    content = re.sub(r'\*\*Total Emails Analyzed:\*\* 27', '**Total Emails Analyzed:** 26', content)
    
    # Recalculate all rates to $60/hr
    # Find all rate calculations and update them
    content = re.sub(r'\*\*Rate:\*\* \$54\.08/hour', '**Rate:** $60.00/hour', content)
    content = re.sub(r'\*\*Rate:\*\* \$68\.50/hour', '**Rate:** $60.00/hour', content)
    content = re.sub(r'\*\*Rate:\*\* \$90\.14/hour', '**Rate:** $60.00/hour', content)
    
    # Find all compensation lines and recalculate
    def recalc_compensation(match):
        hours_match = re.search(r'(\d+\.?\d*)\s+hours', match.group(0), re.IGNORECASE)
        if hours_match:
            hours = float(hours_match.group(1))
            new_comp = hours * 60
            return f'**Compensation:** ${new_comp:.2f}'
        return match.group(0)
    
    content = re.sub(r'\*\*Compensation:\*\* \$[\d.]+', recalc_compensation, content)
    
    # Update period references
    content = re.sub(r'Period 1 \(Nov 2012 - Oct 2015\) @ \$54\.08/hr', 'Period 1 (Nov 2012 - Oct 2015) @ $60.00/hr', content)
    content = re.sub(r'Period 2 \(Oct 2015 - Aug 2019\) @ \$68\.50/hr', 'Period 2 (Oct 2015 - Aug 2019) @ $60.00/hr', content)
    content = re.sub(r'Period 3 \(Sept 2019 - Present\) @ \$90\.14/hr', 'Period 3 (Sept 2019 - Present) @ $60.00/hr', content)
    
    with open('ADMINISTRATION-WORKLOG-ALL-OTHER-EMAILS.md', 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("✓ Fixed ADMINISTRATION-WORKLOG-ALL-OTHER-EMAILS.md")
    print("  - Removed Texas property email (Email #2)")
    print("  - Recalculated all rates to $60/hr flat")

def fix_timothy_west_emails():
    """Fix ADMINISTRATION-WORKLOG-TIMOTHY-WEST-EMAILS.md"""
    
    with open('ADMINISTRATION-WORKLOG-TIMOTHY-WEST-EMAILS.md', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Recalculate all rates to $60/hr
    content = re.sub(r'\*\*Rate:\*\* \$54\.08/hour', '**Rate:** $60.00/hour', content)
    content = re.sub(r'\*\*Rate:\*\* \$68\.50/hour', '**Rate:** $60.00/hour', content)
    content = re.sub(r'\*\*Rate:\*\* \$90\.14/hour', '**Rate:** $60.00/hour', content)
    
    # Find all compensation lines and recalculate
    def recalc_compensation(match):
        # Try to find hours in the surrounding context
        full_text = match.string[max(0, match.start()-500):match.start()]
        hours_match = re.search(r'(\d+\.?\d*)\s+hours', full_text, re.IGNORECASE)
        if hours_match:
            hours = float(hours_match.group(1))
            new_comp = hours * 60
            return f'**Compensation:** ${new_comp:.2f}'
        return match.group(0)
    
    content = re.sub(r'\*\*Compensation:\*\* \$[\d.]+', recalc_compensation, content)
    
    # Update period references  
    content = re.sub(r'@ \$54\.08/hr', '@ $60.00/hr', content)
    content = re.sub(r'@ \$68\.50/hr', '@ $60.00/hr', content)
    content = re.sub(r'@ \$90\.14/hr', '@ $60.00/hr', content)
    
    with open('ADMINISTRATION-WORKLOG-TIMOTHY-WEST-EMAILS.md', 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("✓ Fixed ADMINISTRATION-WORKLOG-TIMOTHY-WEST-EMAILS.md")
    print("  - Recalculated all rates to $60/hr flat")

def calculate_new_totals():
    """Calculate new totals for both files"""
    
    # ALL-OTHER-EMAILS
    with open('ADMINISTRATION-WORKLOG-ALL-OTHER-EMAILS.md', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find all time estimates
    times = re.findall(r'\*\*Time Estimate:\*\* ([\d.]+) hours?', content)
    total_hours = sum(float(t) for t in times)
    total_comp = total_hours * 60
    
    print(f"\nALL-OTHER-EMAILS totals:")
    print(f"  Total Hours: {total_hours}")
    print(f"  Total Compensation: ${total_comp:.2f}")
    
    # TIMOTHY-WEST-EMAILS  
    with open('ADMINISTRATION-WORKLOG-TIMOTHY-WEST-EMAILS.md', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Uses different format: **Estimated Time:** **3.0 hours**
    times = re.findall(r'\*\*Estimated Time:\*\* \*\*([\d.]+) hours?\*\*', content)
    total_hours_tw = sum(float(t) for t in times)
    total_comp_tw = total_hours_tw * 60
    
    print(f"\nTIMOTHY-WEST-EMAILS totals:")
    print(f"  Total Hours: {total_hours_tw}")
    print(f"  Total Compensation: ${total_comp_tw:.2f}")
    
    grand_total_hours = total_hours + total_hours_tw
    grand_total_comp = grand_total_hours * 60
    
    print(f"\nCOMBINED EMAIL WORKLOGS:")
    print(f"  Total Hours: {grand_total_hours}")
    print(f"  Total Compensation: ${grand_total_comp:.2f}")

if __name__ == '__main__':
    print("Fixing email worklogs...\n")
    fix_all_other_emails()
    print()
    fix_timothy_west_emails()
    print()
    calculate_new_totals()
