"""File renaming logic based on extracted information"""
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, Optional
import logging
import re

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class FileRenamer:
    """Generate new filenames based on extracted document information"""

    def __init__(self, dry_run: bool = False):
        """
        Initialize file renamer

        Args:
            dry_run: If True, don't actually rename files, just show what would happen
        """
        self.dry_run = dry_run

    def sanitize_filename(self, name: str) -> str:
        """
        Clean filename component to be filesystem-safe

        Args:
            name: Raw filename component

        Returns:
            Sanitized filename component
        """
        # Remove or replace invalid characters
        name = re.sub(r'[<>:"/\\|?*]', '', name)
        # Replace multiple spaces with single space
        name = re.sub(r'\s+', ' ', name)
        # Trim
        name = name.strip()
        # Replace spaces with hyphens
        name = name.replace(' ', '-')
        return name

    def generate_filename(
        self,
        original_path: Path,
        extracted_info: Dict[str, Any],
        max_length: int = 200
    ) -> str:
        """
        Generate new filename based on extracted information

        Format: YYYY-MM-DD.<property> - <vendor> - <doc_type> - <account>.<ext>

        Args:
            original_path: Original file path
            extracted_info: Dictionary with extracted information
            max_length: Maximum filename length

        Returns:
            New filename (without directory)
        """
        parts = []

        # 1. Date prefix (required)
        best_date = extracted_info.get('best_date')
        if best_date:
            date_str = best_date.strftime('%Y-%m-%d')
            parts.append(date_str)
        else:
            # If no date found, use a placeholder
            parts.append('UNKNOWN-DATE')
            logger.warning(f"No date found for {original_path.name}")

        # 2. Property address (if found)
        property_addr = extracted_info.get('property')
        if property_addr:
            parts.append(property_addr)

        # 3. Vendor name (if found)
        vendors = extracted_info.get('vendors', [])
        if vendors:
            # Use first vendor found
            vendor = self.sanitize_filename(vendors[0])
            parts.append(vendor)

        # 4. Document type (if found)
        doc_type = extracted_info.get('doc_type')
        if doc_type:
            parts.append(doc_type.title())

        # 5. Account number (if found and not too long)
        account_numbers = extracted_info.get('account_numbers', [])
        if account_numbers:
            account = account_numbers[0]
            if len(account) <= 15:  # Don't add very long account numbers
                parts.append(f"Acct-{account}")

        # If we only have date (or date + placeholder), add original filename info
        if len(parts) <= 2:
            # Extract meaningful parts from original filename
            orig_name = original_path.stem
            # Remove common scanner prefixes
            orig_name = re.sub(r'^(Scan|scan|IMG|img)0*', '', orig_name)
            if orig_name and len(orig_name) > 2:
                parts.append(self.sanitize_filename(orig_name))

        # Join parts
        new_name = '.'.join([parts[0], '-'.join(parts[1:])]) if len(parts) > 1 else parts[0]

        # Add extension
        extension = original_path.suffix
        new_filename = f"{new_name}{extension}"

        # Ensure not too long
        if len(new_filename) > max_length:
            # Truncate the middle parts
            excess = len(new_filename) - max_length
            new_name = new_name[:-excess]
            new_filename = f"{new_name}{extension}"

        return new_filename

    def rename_file(
        self,
        original_path: Path,
        extracted_info: Dict[str, Any]
    ) -> Optional[Path]:
        """
        Rename a file based on extracted information

        Args:
            original_path: Original file path
            extracted_info: Dictionary with extracted information

        Returns:
            New file path if renamed, None if skipped
        """
        new_filename = self.generate_filename(original_path, extracted_info)

        # Skip if filename already starts with a date
        if re.match(r'^\d{4}-\d{2}-\d{2}', original_path.name):
            logger.info(f"Skipping {original_path.name} (already has date prefix)")
            return None

        # Check if new name is different
        if new_filename == original_path.name:
            logger.info(f"No change needed for {original_path.name}")
            return None

        # Generate new path
        new_path = original_path.parent / new_filename

        # Check for conflicts
        if new_path.exists():
            # Add suffix to avoid overwriting
            counter = 1
            base_name = new_path.stem
            extension = new_path.suffix
            while new_path.exists():
                new_filename = f"{base_name}-{counter}{extension}"
                new_path = original_path.parent / new_filename
                counter += 1
            logger.warning(f"File conflict - using: {new_filename}")

        # Rename or show what would happen
        if self.dry_run:
            logger.info(f"[DRY RUN] Would rename:")
            logger.info(f"  FROM: {original_path.name}")
            logger.info(f"  TO:   {new_filename}")
            return new_path
        else:
            try:
                original_path.rename(new_path)
                logger.info(f"Renamed:")
                logger.info(f"  FROM: {original_path.name}")
                logger.info(f"  TO:   {new_filename}")
                return new_path
            except Exception as e:
                logger.error(f"Failed to rename {original_path.name}: {e}")
                return None


if __name__ == "__main__":
    # Test filename generation
    from datetime import datetime

    test_path = Path("Scan0123.pdf")
    test_info = {
        'best_date': datetime(2013, 2, 15),
        'vendors': ['Wells Fargo'],
        'account_numbers': ['1234567890'],
        'property': '109-Penn-Ave',
        'doc_type': 'bill'
    }

    renamer = FileRenamer(dry_run=True)
    new_name = renamer.generate_filename(test_path, test_info)

    print(f"Original: {test_path.name}")
    print(f"New:      {new_name}")
