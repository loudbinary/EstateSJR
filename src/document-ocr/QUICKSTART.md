# Quick Start Guide

## Installation (5 minutes)

### 1. Install Tesseract OCR

**Windows:**
1. Download: https://github.com/UB-Mannheim/tesseract/wiki
2. Run installer (use default location: `C:\Program Files\Tesseract-OCR\`)

### 2. Install Python Dependencies

```bash
cd C:\Users\charl\AI\EstateLawyer\SJR\src\document-ocr
pip install -r requirements.txt
```

Or run:
```bash
setup.bat
```

## First Test (1 minute)

Test on a single file:

```bash
python ocr_extractor.py "../../MISSING-DOCS-STAGING/03-PROPERTIES/01-109-PENNSYLVANIA-AVE/Property-Taxes/Scan0018.pdf"
```

This will show you the extracted text.

## Dry Run Test (2 minutes)

Preview what the tool would do (no actual renaming):

```bash
python process_documents.py --dry-run --max-files 5
```

You'll see:
- Which files would be renamed
- What the new names would be
- What information was extracted (dates, vendors, etc.)

## Process Specific Folder

Process just one property folder:

```bash
python process_documents.py "../../MISSING-DOCS-STAGING/03-PROPERTIES/01-109-PENNSYLVANIA-AVE/Property-Taxes" --dry-run
```

## Actually Rename Files

**⚠️ IMPORTANT: Backup your files first!**

Once you're satisfied with the dry run:

```bash
python process_documents.py "../../MISSING-DOCS-STAGING/03-PROPERTIES/01-109-PENNSYLVANIA-AVE/Property-Taxes"
```

(Note: Remove `--dry-run` to actually rename)

Or set `DRY_RUN = False` in `config.py`

## Check Results

After processing, review:

1. **Console output** - Shows summary statistics
2. **processing_results.json** - Detailed results for each file

```bash
# View summary
python -c "import json; data=json.load(open('processing_results.json')); print(json.dumps(data['stats'], indent=2))"
```

## Common Issues

### "Tesseract not found"

```bash
python process_documents.py --tesseract-cmd "C:\Program Files\Tesseract-OCR\tesseract.exe"
```

### "pdf2image error"

Install Poppler:
- Download: https://github.com/oschwartz10612/poppler-windows/releases
- Extract to C:\poppler
- Add C:\poppler\Library\bin to PATH

Or use Chocolatey: `choco install poppler`

## Next Steps

1. **Test on small batches** - Use `--max-files` to test incrementally
2. **Review results** - Check `processing_results.json` for accuracy
3. **Adjust patterns** - Edit `config.py` to add more vendors/patterns
4. **Process all files** - Once confident, process the entire MISSING-DOCS-STAGING

## Tips

- Always use `--dry-run` first
- Process one category at a time (banking, properties, etc.)
- Review files with "UNKNOWN-DATE" manually
- Keep processing_results.json for your records
