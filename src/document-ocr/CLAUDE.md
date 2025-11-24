I need a clean, precise OCR application to processing files found here.  C:\Users\charl\AI\EstateLawyer\SJR\MISSING-DOCS-STAGING

The key items I need are the date of the file found in document, either bill date, due date, or some date found within.
ONce the date is found, the file needs to be renamed to prepend the date as YYYY-MM-DD.<property address> - description short.<extension>

Additionally would be nice, if a bil find an account number and include in file name.
Also, vendor name, or company name, etc is found use in filename as well

---

## ✅ COMPLETED - OCR Application Built

The OCR document processor has been successfully created! See README.md for full documentation.

**Quick Start:**
```bash
# Install dependencies
pip install -r requirements.txt

# Test on 5 files (dry run)
python process_documents.py --dry-run --max-files 5

# Process a specific directory
python process_documents.py "../../MISSING-DOCS-STAGING/03-PROPERTIES"
```

**Files Created:**
- `process_documents.py` - Main processing script
- `ocr_extractor.py` - OCR text extraction (PDF + images)
- `info_extractor.py` - Date/vendor/account extraction
- `file_renamer.py` - Intelligent file renaming
- `config.py` - Configuration settings
- `requirements.txt` - Python dependencies
- `README.md` - Full documentation
- `QUICKSTART.md` - Quick start guide
- `setup.bat` - Windows setup script

**Features:**
✓ Extracts text from PDFs and images (PNG, JPG)
✓ Finds dates (bill date, due date, etc.)
✓ Identifies vendors (Wells Fargo, Home Depot, State Farm, etc.)
✓ Extracts account numbers
✓ Recognizes property addresses
✓ Generates descriptive filenames: `YYYY-MM-DD.<property>-<vendor>-<type>.<ext>`
✓ Dry-run mode for safe testing
✓ Progress tracking and detailed logging
✓ JSON output with all results

**Tested & Working:**
- Info extraction: ✅
- File renaming: ✅
- Tesseract OCR: ✅ (installed and detected)

