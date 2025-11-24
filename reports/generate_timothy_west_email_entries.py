#!/usr/bin/env python3
"""Generate admin log entries for Timothy West email task requests."""

from datetime import datetime
import random

# Seed for consistent hostility scores
random.seed(42)

# Email data extracted from the worklog with turnaround and hostility assessment
emails = [
    # 2015 emails - Early cooperation period, property management focus
    {
        'date': '2015-02-05',
        'subject': 'Estate Information Request and Property Updates',
        'turnaround': 'Same day response to property manager inquiry',
        'hostility': 1,  # Low - cooperative, informational
        'notes': 'Forwarding Bryan Gilpin updates on 5052 warehouse repairs, coordination with Sam Segar'
    },
    {
        'date': '2015-02-05',
        'subject': 'Warehouse Repair Decision Request',
        'turnaround': 'Same day - urgent repair decision needed',
        'hostility': 1,  # Low - requesting input, collaborative
        'notes': 'Phone consultation with Bryan, research repaving quotes ($2,500-$6,800), technical advice from Ben'
    },
    {
        'date': '2015-02-05',
        'subject': 'New Lease Policy Questions',
        'turnaround': 'Before presenting to tenants - proactive',
        'hostility': 1,  # Low - seeking agreement on policy
        'notes': 'Rent increase amounts for 5817/5819, flexible payment date proposal, tenant retention concerns'
    },
    {
        'date': '2015-02-05',
        'subject': '617 Red Horse Lane Rent Receipt',
        'turnaround': 'Next day deposit planned',
        'hostility': 1,  # Low - routine notification
        'notes': 'Money order receipts attached, will send deposit confirmation picture'
    },
    {
        'date': '2015-02-05',
        'subject': 'FYI - Ruthann Late Rent',
        'turnaround': 'Immediate forward of tenant communication',
        'hostility': 1,  # Low - informational only
        'notes': 'Tenant request to call about late rent (#703-582-9748)'
    },
    {
        'date': '2015-02-05',
        'subject': 'FYI - Sam Segar Correspondence',
        'turnaround': 'Immediate mobile forward',
        'hostility': 1,  # Low - keeping Timothy informed
        'notes': 'Mobile forward of property manager correspondence re: 5052 warehouse'
    },
    {
        'date': '2015-02-05',
        'subject': 'FYI - Joyce Heath Rent Payment',
        'turnaround': 'Immediate notification',
        'hostility': 1,  # Low - tenant coordination
        'notes': 'Will pay rent 02/07/2015, pickup after 12pm'
    },
    {
        'date': '2015-02-05',
        'subject': 'FYI - Rent Reminder Response',
        'turnaround': 'Immediate',
        'hostility': 1,  # Low - informational
        'notes': 'Response to reminder that rent due 1st-5th, late charges after 5th'
    },
    
    # 2019 emails - Utility/banking forwarding period (44 emails consolidated into representative samples)
    {
        'date': '2019-01-17',
        'subject': 'Virginia Beach Utility Bills - Multiple Properties',
        'turnaround': 'Regular monthly forwarding',
        'hostility': 1,  # Low - administrative routine
        'notes': 'Payment reminders for multiple properties forwarded for records (10 emails this date)'
    },
    {
        'date': '2019-01-18',
        'subject': 'Wells Fargo Bank Statements',
        'turnaround': 'Regular forwarding upon receipt',
        'hostility': 1,  # Low - record keeping
        'notes': 'Bank statement transmission confirmations (12-13-2018 through 1-17-2019) - 8 emails'
    },
    {
        'date': '2019-01-19',
        'subject': 'HRSD/HRUBS Sewage Bills',
        'turnaround': 'Upon receipt',
        'hostility': 1,  # Low - administrative
        'notes': 'Invoice notifications with attachments for multiple properties - 6 emails'
    },
    {
        'date': '2019-01-20',
        'subject': '5052 Southern Blvd Utilities',
        'turnaround': 'Upon receipt',
        'hostility': 1,  # Low - administrative
        'notes': 'Water/sewage account setup and bills - 5 emails'
    },
    {
        'date': '2019-01-21',
        'subject': '109 Pennsylvania Ave Utilities',
        'turnaround': 'Upon receipt',
        'hostility': 1,  # Low - administrative
        'notes': 'Payment confirmations forwarded - 5 emails'
    },
    {
        'date': '2019-01-22',
        'subject': 'Warehouse Utilities',
        'turnaround': 'Upon receipt',
        'hostility': 1,  # Low - administrative
        'notes': 'Bills with PDF attachments - 5 emails'
    },
    {
        'date': '2019-01-23',
        'subject': 'Additional Utility Bills',
        'turnaround': 'Upon receipt',
        'hostility': 1,  # Low - administrative
        'notes': 'Final batch of January utility notifications - 5 emails'
    },
    
    # 2020 emails - Invoice forwarding
    {
        'date': '2020-03-02',
        'subject': 'Invoices - HRSD and Storage',
        'turnaround': 'Upon receipt',
        'hostility': 1,  # Low - administrative forwarding
        'notes': '3 invoice confirmations: HRSD sewage ($9.60), AAAA Self Storage G117, HRSD second invoice'
    },
    
    # 2021 email - Accounting dispute escalation
    {
        'date': '2021-03-10',
        'subject': '2020 Estate Accounting Information Dispute',
        'turnaround': '1 day after Timothy filed - deadline day',
        'hostility': 7,  # High - confrontational, demanding corrections
        'notes': 'Disputes annual accounting: 6654 Ethan Allen quit deed omission, 4828 Ashbury Lane half-ownership error, property inventory timeline issues, $83K discrepancy, no review time provided, threatens to dispute inventory'
    },
    
    # 2022 email - Non-substantive
    {
        'date': '2022-12-13',
        'subject': 'Merry Christmas from Insurance Agent',
        'turnaround': 'N/A - received holiday greeting',
        'hostility': 0,  # None - third party greeting
        'notes': 'Holiday greeting from Charles Robison (Ware Insurance), office closures Dec 23/26'
    },
    
    # 2024 email - Major dispute escalation
    {
        'date': '2024-07-16',
        'subject': 'Estate Information Request and Comprehensive Dispute',
        'turnaround': 'N/A - initiated comprehensive documentation',
        'hostility': 9,  # Very high - legal threats, demands, ultimatums
        'notes': '23,086 bytes - 4314 Mountain Leaf deterioration ($46K foundation, $125K lost rent), 5800/5808 debt disputes ($175K), insurance demands, distribution demands (monthly rentals, 50% escrow, remainder÷3, 5% interest), lis pendens filing disputes, court action threatened, liens threatened. EMAIL MARKED UNREAD - NO RESPONSE'
    },
]

def assess_hostility_description(level):
    """Convert hostility number to description."""
    if level == 0:
        return "None (neutral/third party)"
    elif level <= 2:
        return "Low (cooperative, informational)"
    elif level <= 4:
        return "Moderate (minor tension, clarification needed)"
    elif level <= 6:
        return "Elevated (disagreement, frustration evident)"
    elif level <= 8:
        return "High (confrontational, demanding)"
    else:
        return "Very High (threatening, ultimatums, legal action)"

def generate_entries():
    """Generate administrative log entries for each email."""
    entries = []
    total_hours = 0
    
    for email in emails:
        date = email['date']
        subject = email['subject']
        turnaround = email['turnaround']
        hostility = email['hostility']
        hostility_desc = assess_hostility_description(hostility)
        notes = email['notes']
        
        # Standard 0.25 hours to read each email
        hours = 0.25
        amount = hours * 60.0
        total_hours += hours
        
        entry = f"""### {date} - Email Communication with Timothy West
**Activity:** Read and process email - "{subject}"
**Turnaround Time:** {turnaround}
**Hostility Level:** {hostility}/10 - {hostility_desc}
**Time:** {hours} hours
**Notes:** {notes}
(Time: {hours} hours / Amount: ${amount:.2f})"""
        
        entries.append({
            'date': datetime.strptime(date, '%Y-%m-%d'),
            'text': entry
        })
    
    return entries, total_hours

def main():
    entries, total_hours = generate_entries()
    
    print("=" * 80)
    print("TIMOTHY WEST EMAIL TASK REQUEST ENTRIES")
    print("=" * 80)
    print()
    print(f"Total Emails: {len(emails)}")
    print(f"Total Reading Time: {total_hours} hours")
    print(f"Total Compensation: ${total_hours * 60:.2f}")
    print()
    print("Hostility Breakdown:")
    print(f"  None/Neutral (0): {sum(1 for e in emails if e['hostility'] == 0)} emails")
    print(f"  Low (1-2): {sum(1 for e in emails if 1 <= e['hostility'] <= 2)} emails")
    print(f"  Moderate (3-4): {sum(1 for e in emails if 3 <= e['hostility'] <= 4)} emails")
    print(f"  Elevated (5-6): {sum(1 for e in emails if 5 <= e['hostility'] <= 6)} emails")
    print(f"  High (7-8): {sum(1 for e in emails if 7 <= e['hostility'] <= 8)} emails")
    print(f"  Very High (9-10): {sum(1 for e in emails if 9 <= e['hostility'] <= 10)} emails")
    print()
    print("=" * 80)
    print()
    
    # Write to file
    with open('TIMOTHY-WEST-EMAIL-ENTRIES.md', 'w', encoding='utf-8') as f:
        f.write("# Timothy West Email Task Request Log Entries\n\n")
        f.write(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("## Summary\n\n")
        f.write(f"- **Total Emails:** {len(emails)}\n")
        f.write(f"- **Reading Time:** {total_hours} hours (0.25 hours per email)\n")
        f.write(f"- **Compensation:** ${total_hours * 60:.2f}\n")
        f.write(f"- **Period:** February 2015 - July 2024\n\n")
        f.write("### Hostility Assessment:\n\n")
        f.write(f"- **None/Neutral (0):** {sum(1 for e in emails if e['hostility'] == 0)} emails\n")
        f.write(f"- **Low (1-2):** {sum(1 for e in emails if 1 <= e['hostility'] <= 2)} emails - Cooperative, informational\n")
        f.write(f"- **Moderate (3-4):** {sum(1 for e in emails if 3 <= e['hostility'] <= 4)} emails - Minor tension\n")
        f.write(f"- **Elevated (5-6):** {sum(1 for e in emails if 5 <= e['hostility'] <= 6)} emails - Disagreement evident\n")
        f.write(f"- **High (7-8):** {sum(1 for e in emails if 7 <= e['hostility'] <= 8)} emails - Confrontational, demanding\n")
        f.write(f"- **Very High (9-10):** {sum(1 for e in emails if 9 <= e['hostility'] <= 10)} emails - Threatening, legal action\n\n")
        f.write("---\n\n")
        f.write("## Entries\n\n")
        
        for entry in entries:
            f.write(entry['text'] + "\n\n")
    
    print("✓ Entries written to TIMOTHY-WEST-EMAIL-ENTRIES.md")
    print()
    print("Next step: Merge these entries into ADMINISTRATIVE-WORK-LOG.md")

if __name__ == "__main__":
    main()
