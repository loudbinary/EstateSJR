"""Extract structured information from OCR text"""
import re
from datetime import datetime
from typing import List, Optional, Dict, Any
from dateutil import parser as date_parser
import logging

from config import (
    DATE_PATTERNS,
    VENDOR_PATTERNS,
    ACCOUNT_PATTERNS,
    PROPERTY_PATTERNS,
    DOC_TYPE_KEYWORDS
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class InfoExtractor:
    """Extract dates, vendors, account numbers, and other info from text"""

    def extract_dates(self, text: str, max_dates: int = 5) -> List[datetime]:
        """
        Extract dates from text

        Args:
            text: OCR extracted text
            max_dates: Maximum number of dates to return

        Returns:
            List of datetime objects, sorted by likelihood (most recent first)
        """
        found_dates = []

        # Try multiple date patterns
        for pattern in DATE_PATTERNS:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                date_str = match.group(0)
                try:
                    # Parse using dateutil for flexibility
                    parsed_date = date_parser.parse(date_str, fuzzy=False)

                    # Filter out unreasonable dates (estate dates: 2012-2018)
                    if 2010 <= parsed_date.year <= 2020:
                        found_dates.append(parsed_date)
                except (ValueError, date_parser.ParserError):
                    continue

        # Remove duplicates and sort
        unique_dates = list(set(found_dates))
        unique_dates.sort(reverse=True)  # Most recent first

        return unique_dates[:max_dates]

    def extract_best_date(self, text: str) -> Optional[datetime]:
        """
        Extract the most likely date from text

        Priority:
        1. Date near keywords: "bill date", "due date", "date", "paid"
        2. Most recent date found
        3. First date in document

        Args:
            text: OCR extracted text

        Returns:
            Best matching datetime or None
        """
        # Look for dates near key phrases
        priority_patterns = [
            r'(?i)bill\s+date[:\s]+([0-9/\-]+)',
            r'(?i)due\s+date[:\s]+([0-9/\-]+)',
            r'(?i)date[:\s]+([0-9/\-]+)',
            r'(?i)paid[:\s]+([0-9/\-]+)',
            r'(?i)invoice\s+date[:\s]+([0-9/\-]+)',
        ]

        for pattern in priority_patterns:
            match = re.search(pattern, text)
            if match:
                try:
                    date_str = match.group(1)
                    parsed = date_parser.parse(date_str, fuzzy=False)
                    if 2010 <= parsed.year <= 2020:
                        logger.debug(f"Found priority date: {parsed}")
                        return parsed
                except (ValueError, date_parser.ParserError):
                    continue

        # Fall back to all dates
        all_dates = self.extract_dates(text)
        if all_dates:
            return all_dates[0]

        return None

    def extract_vendors(self, text: str) -> List[str]:
        """
        Extract vendor/company names from text

        Args:
            text: OCR extracted text

        Returns:
            List of vendor names found
        """
        vendors = []

        for pattern in VENDOR_PATTERNS:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                vendor = match.group(1).strip()
                if vendor not in vendors:
                    vendors.append(vendor)

        return vendors

    def extract_account_numbers(self, text: str) -> List[str]:
        """
        Extract account numbers from text

        Args:
            text: OCR extracted text

        Returns:
            List of account numbers found
        """
        accounts = []

        for pattern in ACCOUNT_PATTERNS:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                # Get the captured group (the actual number)
                account = match.group(1).strip()
                # Clean up the account number
                account = re.sub(r'[^\d\-]', '', account)
                if len(account) >= 5 and account not in accounts:
                    accounts.append(account)

        return accounts

    def extract_property_address(self, text: str) -> Optional[str]:
        """
        Extract property address from text

        Args:
            text: OCR extracted text

        Returns:
            Property identifier or None
        """
        for pattern in PROPERTY_PATTERNS:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                # Return a clean identifier
                found_text = match.group(0)
                # Normalize the address
                if 'penn' in found_text.lower():
                    return "109-Penn-Ave"
                elif '5052' in found_text or 'southern' in found_text.lower():
                    return "5052-Southern-Blvd"
                elif '1613' in found_text or 'clark' in found_text.lower():
                    return "1613-Clark-Ave"
                elif '5808' in found_text:
                    return "5808-W-Hastings"
                elif '5817' in found_text:
                    return "5817-W-Hastings"
                elif '5819' in found_text:
                    return "5819-W-Hastings"
                elif 'colony' in found_text.lower():
                    return "5538-New-Colony"
                elif 'red horse' in found_text.lower():
                    return "617-Red-Horse"

        return None

    def extract_document_type(self, text: str) -> Optional[str]:
        """
        Identify document type from text

        Args:
            text: OCR extracted text

        Returns:
            Document type keyword or None
        """
        text_lower = text.lower()

        # Count keyword occurrences for each type
        type_scores = {}
        for doc_type, keywords in DOC_TYPE_KEYWORDS.items():
            score = sum(text_lower.count(kw) for kw in keywords)
            if score > 0:
                type_scores[doc_type] = score

        if type_scores:
            # Return the type with highest score
            best_type = max(type_scores.items(), key=lambda x: x[1])
            return best_type[0]

        return None

    def extract_all_info(self, text: str) -> Dict[str, Any]:
        """
        Extract all information from text

        Args:
            text: OCR extracted text

        Returns:
            Dictionary with all extracted information
        """
        return {
            'best_date': self.extract_best_date(text),
            'all_dates': self.extract_dates(text),
            'vendors': self.extract_vendors(text),
            'account_numbers': self.extract_account_numbers(text),
            'property': self.extract_property_address(text),
            'doc_type': self.extract_document_type(text),
        }


if __name__ == "__main__":
    # Test the extractor
    test_text = """
    Wells Fargo Bank Statement
    Account Number: 1234567890
    Statement Date: 02/15/2013

    109 Pennsylvania Avenue
    Virginia Beach, VA

    Due Date: 03/01/2013
    """

    extractor = InfoExtractor()
    info = extractor.extract_all_info(test_text)

    print("Extracted Information:")
    print(f"Best Date: {info['best_date']}")
    print(f"All Dates: {info['all_dates']}")
    print(f"Vendors: {info['vendors']}")
    print(f"Account Numbers: {info['account_numbers']}")
    print(f"Property: {info['property']}")
    print(f"Document Type: {info['doc_type']}")
