#!/usr/bin/env python3
"""
Process new emails from chico.russell@gmail.com containing Timothy West correspondence,
SMS conversations, accounting documents, property sales, etc.
"""

import os
import json
import hashlib
from datetime import datetime
from pathlib import Path

# Configuration
DATA_EMAILS_DIR = Path(r"c:\Users\charl\AI\EstateLawyer\SJR\data\emails")
REPORTS_DIR = Path(r"c:\Users\charl\AI\EstateLawyer\SJR\reports")

# Categories for organization
CATEGORIES = {
    'timothy-west-emails': 'Emails to/from Timothy West',
    'sms-conversations': 'SMS text message conversations',
    'accounting-submitted': 'Annual accounting submitted to probate',
    'property-sales': 'Property sale documents and HUD statements',
    'lawyer-correspondence': 'Communications with lawyers',
    'realtor-correspondence': 'Communications with realtors',
    'demands-notices': 'Legal demands and notices',
    'other': 'Other documents'
}

def create_directory_structure():
    """Create organized directory structure for emails."""
    for category in CATEGORIES.keys():
        category_dir = DATA_EMAILS_DIR / category
        category_dir.mkdir(parents=True, exist_ok=True)
    print(f"✓ Created directory structure in {DATA_EMAILS_DIR}")

def calculate_file_hash(file_path):
    """Calculate SHA256 hash of file for deduplication."""
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def load_existing_hashes():
    """Load hashes of existing files to detect duplicates."""
    existing_hashes = {}
    
    # Check all existing email files (excluding incoming folder)
    if DATA_EMAILS_DIR.exists():
        for root, dirs, files in os.walk(DATA_EMAILS_DIR):
            # Skip the incoming directory
            if 'incoming' in dirs:
                dirs.remove('incoming')
            
            for file in files:
                if file == 'email_index.json':
                    continue  # Skip the index file
                file_path = Path(root) / file
                try:
                    file_hash = calculate_file_hash(file_path)
                    existing_hashes[file_hash] = str(file_path)
                except Exception as e:
                    print(f"Warning: Could not hash {file_path}: {e}")
    
    return existing_hashes

def categorize_email(subject, body, attachments):
    """Determine category based on email content."""
    subject_lower = subject.lower()
    body_lower = body.lower() if body else ""
    
    if 'timothy west' in subject_lower or 'timothywest' in subject_lower:
        return 'timothy-west-emails'
    elif 'sms' in subject_lower or 'text message' in subject_lower:
        return 'sms-conversations'
    elif 'accounting' in subject_lower or 'annual report' in subject_lower:
        return 'accounting-submitted'
    elif 'property sale' in subject_lower or 'hud' in subject_lower or 'settlement' in subject_lower:
        return 'property-sales'
    elif 'attorney' in subject_lower or 'lawyer' in subject_lower or 'legal' in subject_lower:
        return 'lawyer-correspondence'
    elif 'realtor' in subject_lower or 'real estate' in subject_lower or 'listing' in subject_lower:
        return 'realtor-correspondence'
    elif 'demand' in subject_lower or 'notice' in subject_lower or 'ultimatum' in subject_lower:
        return 'demands-notices'
    else:
        return 'other'

def extract_date_from_email(email_data):
    """Extract date from email metadata."""
    # Try various date fields
    date_fields = ['date', 'Date', 'internalDate', 'receivedDate']
    for field in date_fields:
        if field in email_data:
            try:
                # Parse date string
                date_str = email_data[field]
                # Handle various date formats
                return datetime.fromisoformat(date_str.replace('Z', '+00:00'))
            except:
                continue
    return datetime.now()

def process_incoming_emails():
    """
    Main function to process emails from chico.russell@gmail.com.
    
    This is a template - you'll need to connect to Gmail API to actually download.
    For now, it sets up the structure and deduplication logic.
    """
    print("=" * 80)
    print("EMAIL PROCESSING FROM chico.russell@gmail.com")
    print("=" * 80)
    print()
    
    # Create directory structure
    create_directory_structure()
    
    # Load existing file hashes for deduplication
    print("Loading existing files for deduplication...")
    existing_hashes = load_existing_hashes()
    print(f"✓ Found {len(existing_hashes)} existing files")
    print()
    
    # Statistics
    stats = {
        'total_processed': 0,
        'duplicates': 0,
        'new_files': 0,
        'by_category': {cat: 0 for cat in CATEGORIES.keys()}
    }
    
    # Create index file
    index_file = DATA_EMAILS_DIR / 'email_index.json'
    email_index = []
    
    # Load existing index if it exists
    if index_file.exists():
        with open(index_file, 'r', encoding='utf-8') as f:
            email_index = json.load(f)
    
    print("=" * 80)
    print("TO MANUALLY PROCESS EMAILS:")
    print("=" * 80)
    print()
    print("1. Download attachments from chico.russell@gmail.com emails")
    print("2. Place files in: c:\\Users\\charl\\AI\\EstateLawyer\\SJR\\data\\emails\\incoming\\")
    print("3. Run this script again to organize and deduplicate")
    print()
    print("Categories created:")
    for category, description in CATEGORIES.items():
        print(f"  - {category}: {description}")
    print()
    
    # Create incoming directory for manual placement
    incoming_dir = DATA_EMAILS_DIR / 'incoming'
    incoming_dir.mkdir(exist_ok=True)
    
    # Check if there are files in incoming directory
    if incoming_dir.exists():
        files_to_process = list(incoming_dir.glob('*'))
        if files_to_process:
            print(f"Found {len(files_to_process)} files in incoming directory")
            print("Processing...")
            
            for file_path in files_to_process:
                if file_path.is_file():
                    try:
                        # Calculate hash
                        file_hash = calculate_file_hash(file_path)
                        
                        # Check for duplicates
                        if file_hash in existing_hashes:
                            print(f"  DUPLICATE: {file_path.name} (matches {existing_hashes[file_hash]})")
                            stats['duplicates'] += 1
                        else:
                            # New file - categorize based on filename
                            # You can enhance this logic based on file content
                            filename = file_path.name.lower()
                            
                            if 'timothy' in filename or 'west' in filename:
                                category = 'timothy-west-emails'
                            elif 'sms' in filename or 'text' in filename:
                                category = 'sms-conversations'
                            elif 'accounting' in filename or 'annual' in filename:
                                category = 'accounting-submitted'
                            elif 'hud' in filename or 'settlement' in filename or 'sale' in filename:
                                category = 'property-sales'
                            elif 'lawyer' in filename or 'attorney' in filename:
                                category = 'lawyer-correspondence'
                            elif 'realtor' in filename or 'realestate' in filename:
                                category = 'realtor-correspondence'
                            elif 'demand' in filename or 'notice' in filename:
                                category = 'demands-notices'
                            else:
                                category = 'other'
                            
                            # Move to appropriate category
                            dest_path = DATA_EMAILS_DIR / category / file_path.name
                            file_path.rename(dest_path)
                            
                            # Add to index
                            email_entry = {
                                'filename': file_path.name,
                                'category': category,
                                'hash': file_hash,
                                'received_date': datetime.now().isoformat(),
                                'file_size': dest_path.stat().st_size,
                                'path': str(dest_path)
                            }
                            email_index.append(email_entry)
                            
                            print(f"  NEW: {file_path.name} → {category}")
                            stats['new_files'] += 1
                            stats['by_category'][category] += 1
                            existing_hashes[file_hash] = str(dest_path)
                        
                        stats['total_processed'] += 1
                        
                    except Exception as e:
                        print(f"  ERROR processing {file_path.name}: {e}")
            
            # Save updated index
            with open(index_file, 'w', encoding='utf-8') as f:
                json.dump(email_index, f, indent=2)
            
            print()
            print("=" * 80)
            print("PROCESSING COMPLETE")
            print("=" * 80)
            print()
            print(f"Total files processed: {stats['total_processed']}")
            print(f"New files: {stats['new_files']}")
            print(f"Duplicates skipped: {stats['duplicates']}")
            print()
            print("Files by category:")
            for category, count in stats['by_category'].items():
                if count > 0:
                    print(f"  {category}: {count}")
        else:
            print("No files found in incoming directory yet.")
            print("Place downloaded email attachments there to process.")
    
    return stats, email_index

def generate_admin_log_entries(email_index):
    """Generate administration log entries for new emails received."""
    
    # Group by date
    entries_by_date = {}
    
    for email in email_index:
        date_str = email['received_date'][:10]  # Get YYYY-MM-DD
        if date_str not in entries_by_date:
            entries_by_date[date_str] = []
        entries_by_date[date_str].append(email)
    
    # Generate log entries
    log_entries = []
    
    for date_str, emails in sorted(entries_by_date.items()):
        date_obj = datetime.fromisoformat(date_str)
        
        # Count by category
        categories = {}
        for email in emails:
            cat = email['category']
            categories[cat] = categories.get(cat, 0) + 1
        
        # Create summary
        summary_parts = []
        for cat, count in categories.items():
            desc = CATEGORIES.get(cat, cat)
            summary_parts.append(f"{count} {desc.lower()}")
        
        summary = ", ".join(summary_parts)
        
        # Calculate time (0.25 hours to receive and organize)
        hours = 0.25
        amount = hours * 60.0
        
        entry = f"""### {date_str} - Email Receipt and Organization
**Activity:** Received and processed emails from chico.russell@gmail.com - {summary}
**Files:** {len(emails)} files organized and deduplicated
**Time:** {hours} hours
(Time: {hours} hours / Amount: ${amount:.2f})"""
        
        log_entries.append(entry)
    
    # Write to file
    output_file = REPORTS_DIR / 'NEW-EMAIL-ENTRIES.md'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("# New Email Receipt Administrative Entries\n\n")
        f.write(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("## Summary\n\n")
        f.write(f"- **Total Emails Processed:** {len(email_index)}\n")
        f.write(f"- **Total Time:** {len(entries_by_date) * 0.25} hours\n")
        f.write(f"- **Total Compensation:** ${len(entries_by_date) * 0.25 * 60:.2f}\n\n")
        f.write("---\n\n")
        f.write("## Entries\n\n")
        
        for entry in log_entries:
            f.write(entry + "\n\n")
    
    print(f"\n✓ Generated admin log entries in {output_file}")
    
    return log_entries

if __name__ == "__main__":
    stats, email_index = process_incoming_emails()
    
    if email_index:
        generate_admin_log_entries(email_index)
    
    print()
    print("=" * 80)
    print("NEXT STEPS:")
    print("=" * 80)
    print()
    print("1. Review organized files in data/emails/ subdirectories")
    print("2. Create Timothy West message context document (line items, no hours)")
    print("3. Update ADMINISTRATIVE-WORK-LOG.md with new entries")
    print("4. Cross-reference against existing Timothy West worklog")
