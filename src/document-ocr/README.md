# Estate Document OCR Processor

Automated OCR-based document processing and renaming tool for estate documents.

## Features

- **OCR Text Extraction**: Extracts text from PDFs and images (PNG, JPG, JPEG)
- **Smart Date Detection**: Identifies bill dates, due dates, and other dates in documents
- **Vendor Identification**: Recognizes common vendors (Wells Fargo, Home Depot, State Farm, etc.)
- **Account Number Extraction**: Finds and extracts account numbers
- **Property Address Recognition**: Identifies estate property addresses
- **Intelligent File Renaming**: Generates descriptive filenames with format:
  ```
  YYYY-MM-DD.<property> - <vendor> - <doc_type> - <account>.<ext>
  ```

## Installation

### Prerequisites

1. **Python 3.8+** - [Download Python](https://www.python.org/downloads/)

2. **Tesseract OCR** - Required for text extraction
   - **Windows**: Download from [UB Mannheim](https://github.com/UB-Mannheim/tesseract/wiki)
     - Install to default location: `C:\Program Files\Tesseract-OCR\`
   - **Mac**: `brew install tesseract`
   - **Linux**: `sudo apt-get install tesseract-ocr`

3. **Poppler** (for PDF processing)
   - **Windows**: Download from [conda-forge](https://anaconda.org/conda-forge/poppler)
     - Or use: `choco install poppler` (if you have Chocolatey)
   - **Mac**: `brew install poppler`
   - **Linux**: `sudo apt-get install poppler-utils`

### Install Python Dependencies

```bash
cd C:\Users\charl\AI\EstateLawyer\SJR\src\document-ocr
pip install -r requirements.txt
```

## Usage

### Basic Usage

Process all documents in MISSING-DOCS-STAGING (dry run by default):

```bash
python process_documents.py
```

### Actually Rename Files

```bash
python process_documents.py --no-dry-run
```

### Process Specific Directory

```bash
python process_documents.py "../../MISSING-DOCS-STAGING/03-PROPERTIES"
```

### Test on Limited Files

```bash
python process_documents.py --max-files 10 --dry-run
```

### Full Command Options

```bash
python process_documents.py [directory] [options]

Options:
  --tesseract-cmd PATH    Path to tesseract executable
                          (e.g., "C:\Program Files\Tesseract-OCR\tesseract.exe")
  --dry-run               Preview changes without renaming (default: True)
  --no-dry-run            Actually rename files
  --no-recursive          Don't search subdirectories
  --max-files N           Process only first N files (for testing)
  --output FILE           Save results to JSON file (default: processing_results.json)
```

## Configuration

Edit `config.py` to customize:

- **Date patterns**: Adjust date extraction patterns
- **Vendor patterns**: Add estate-specific vendors
- **Property patterns**: Add more property addresses
- **Document type keywords**: Customize document classification
- **DRY_RUN**: Set default dry-run behavior

## Examples

### Example 1: Preview Renaming

```bash
python process_documents.py --dry-run --max-files 5
```

Output:
```
[DRY RUN] Would rename:
  FROM: Scan0123.pdf
  TO:   2013-02-15.109-Penn-Ave-City-of-Virginia-Beach-Water-Bill.pdf
```

### Example 2: Process Property Tax Documents

```bash
python process_documents.py "../../MISSING-DOCS-STAGING/03-PROPERTIES/01-109-PENNSYLVANIA-AVE/Property-Taxes"
```

### Example 3: Test Single File

```bash
python ocr_extractor.py "../../MISSING-DOCS-STAGING/03-PROPERTIES/01-109-PENNSYLVANIA-AVE/Property-Taxes/Scan0018.pdf"
```

## File Naming Format

The tool generates filenames in this format:

```
YYYY-MM-DD.<property> - <vendor> - <doc_type> - <account>.<ext>
```

**Components** (all optional except date):
- **Date**: Bill date, due date, or document date
- **Property**: Property address identifier (e.g., "109-Penn-Ave")
- **Vendor**: Company/vendor name (e.g., "Wells-Fargo", "Home-Depot")
- **Document Type**: bill, receipt, tax, check, etc.
- **Account Number**: Account or policy number (if found)

**Examples**:
- `2013-02-15.109-Penn-Ave-City-of-Virginia-Beach-Water-Bill.pdf`
- `2013-05-20.Wells-Fargo-Check-Acct-1234567890.png`
- `2014-01-15.5052-Southern-Blvd-Dominion-Power-Bill.pdf`

## Troubleshooting

### Tesseract Not Found

If you get "tesseract not found" error:

```bash
python process_documents.py --tesseract-cmd "C:\Program Files\Tesseract-OCR\tesseract.exe"
```

Or set it in `config.py`.

### Poor OCR Quality

- Ensure images are high resolution (300+ DPI)
- Check that documents are properly scanned (not skewed/rotated)
- Try adjusting TESSERACT_CONFIG in config.py

### No Dates Found

Some documents may not have recognizable dates. These will be renamed with:
- `UNKNOWN-DATE.<other-info>.<ext>`

Review the `processing_results.json` file for files with no dates found.

### Memory Issues with Large PDFs

The tool processes only the first 3 pages of PDFs for OCR by default. Adjust `max_pages` in `ocr_extractor.py` if needed.

## Output Files

### processing_results.json

Contains detailed results for each processed file:

```json
{
  "stats": {
    "processed": 100,
    "renamed": 85,
    "skipped": 10,
    "errors": 5,
    "no_date_found": 3
  },
  "results": [
    {
      "original_path": "Scan0123.pdf",
      "success": true,
      "new_path": "2013-02-15.109-Penn-Ave-Water-Bill.pdf",
      "extracted_info": {
        "best_date": "2013-02-15",
        "vendors": ["City of Virginia Beach"],
        "account_numbers": ["123456"],
        "property": "109-Penn-Ave",
        "doc_type": "bill"
      }
    }
  ]
}
```

## Project Structure

```
document-ocr/
├── config.py              # Configuration settings
├── ocr_extractor.py       # OCR text extraction
├── info_extractor.py      # Date/vendor/account extraction
├── file_renamer.py        # File renaming logic
├── process_documents.py   # Main processing script
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Notes

- **Backup First**: Always backup your documents before running without --dry-run
- **Review Results**: Check processing_results.json for accuracy
- **Iterative Improvement**: Add patterns to config.py as you encounter new vendors/formats
- **Estate-Specific**: This tool is configured for Sarah Jane Russell Estate documents (2012-2018)

## Support

For issues or questions:
1. Check processing_results.json for error details
2. Review the log output for warnings
3. Test with --dry-run and --max-files first
4. Adjust patterns in config.py for better accuracy
