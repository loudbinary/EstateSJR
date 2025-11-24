"""Configuration for the OCR document processor"""
import os
from pathlib import Path

# Base directories
BASE_DIR = Path(__file__).parent.parent.parent
STAGING_DIR = BASE_DIR / "MISSING-DOCS-STAGING"

# File extensions to process
SUPPORTED_EXTENSIONS = {'.pdf', '.png', '.jpg', '.jpeg'}

# OCR settings
TESSERACT_CONFIG = '--oem 3 --psm 6'  # LSTM OCR Engine, assume uniform block of text

# Date extraction patterns
DATE_PATTERNS = [
    # Common date formats
    r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b',  # MM/DD/YYYY, MM-DD-YYYY
    r'\b\d{4}[/-]\d{1,2}[/-]\d{1,2}\b',    # YYYY-MM-DD, YYYY/MM/DD
    r'\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2},? \d{4}\b',  # Month DD, YYYY
    r'\b\d{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{4}\b',    # DD Month YYYY
]

# Vendor/Company patterns (common in estate documents)
VENDOR_PATTERNS = [
    r'(?i)\b(home depot|lowes|harbor freight)\b',
    r'(?i)\b(state farm|travelers|ohio casualty)\b',
    r'(?i)\b(dominion|vepco|power company)\b',
    r'(?i)\b(wells fargo|bank of america|suntrust)\b',
    r'(?i)\b(city of .*?)\b',
    r'(?i)\b(hrsd)\b',
]

# Account number patterns
ACCOUNT_PATTERNS = [
    r'(?i)account\s*(?:#|number|no\.?)?\s*:?\s*([0-9\-]{5,})',
    r'(?i)acct\s*(?:#|number|no\.?)?\s*:?\s*([0-9\-]{5,})',
    r'(?i)policy\s*(?:#|number|no\.?)?\s*:?\s*([0-9\-]{5,})',
]

# Property address patterns (from the estate)
PROPERTY_PATTERNS = [
    r'(?i)109\s*penn',
    r'(?i)5052\s*southern',
    r'(?i)1613\s*clark',
    r'(?i)5808\s*(?:west\s*)?hastings',
    r'(?i)5817\s*(?:west\s*)?hastings',
    r'(?i)5819\s*(?:west\s*)?hastings',
    r'(?i)5538\s*new\s*colony',
    r'(?i)617\s*red\s*horse',
]

# Document type keywords
DOC_TYPE_KEYWORDS = {
    'bill': ['bill', 'invoice', 'statement'],
    'receipt': ['receipt', 'paid'],
    'tax': ['tax', 'assessment', 'levy'],
    'check': ['check', 'cheque'],
    'water': ['water', 'sewer', 'hrsd'],
    'power': ['electric', 'power', 'dominion', 'vepco'],
    'insurance': ['insurance', 'policy', 'premium'],
}

# Dry run mode (set to True to preview without renaming)
DRY_RUN = False
