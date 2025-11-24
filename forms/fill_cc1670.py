import sys
from pathlib import Path
from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch

PDF_PATH = Path(r"c:\Users\charl\AI\EstateLawyer\SJR\forms\cc1670.pdf")
OUTPUT_FILLED = Path(r"c:\Users\charl\AI\EstateLawyer\SJR\forms\cc1670-filled.pdf")
FIELDS_DUMP = Path(r"c:\Users\charl\AI\EstateLawyer\SJR\forms\cc1670-fields.txt")

# Data prepared based on inventory (Parts) – mapped to actual PDF field names.
DATA_MAP = {
    # Header
    "Decedent": "Sarah Jane Russell",
    "Court": "Virginia Beach Circuit Court",
    "FileNo": "[Insert File No]",
    "User": "Charles Ellwood Russell; Timothy Jay West",
    "Month": "10",
    "Day": "06",
    "Year": "2012",
    # Part totals (Value1–Value5 correspond to parts 1–5)
    "Value1": "9435.90",   # Part 1 total
    "Value2": "0.00",      # Part 2 total (none)
    "Value3": "0.00",      # Part 3 total (no power of sale)
    "Value4": "1424000.00",# Part 4 total (VA real estate)
    "Value5": "55100.00",  # Part 5 total (non-VA real estate)
}

# Line item data (for manual overlay if no interactive fields)
PART1_ITEMS = [
    ("WellsFargo Estate Checking", "1992.00"),
    ("Grandfather Clock", "200.00"),
    ("Dining Room Table", "500.00"),
    ("China Cabinet", "500.00"),
    ("Dressers (2)", "500.00"),
    ("Secretary", "500.00"),
    ("Household Miscellaneous Set", "500.00"),
    ("Mirrors", "500.00"),
    ("Picture Set 1", "250.00"),
    ("Picture Set 2", "250.00"),
    ("Other Misc Group", "500.00"),
    ("Kitchen Bar Furniture", "500.00"),
    ("Forest Lawn Plot 1", "900.00"),
    ("Forest Lawn Plot 2", "900.00"),
    ("Springhill Plot 2", "127.50"),
    ("Springhill Plots 3-12 (8 @102.05)", "816.40"),
]
PART4_ITEMS = [
    ("6654 Ethan Allen Lane", "135500.00"),
    ("4314 Mountain Leaf Court", "183900.00"),
    ("4828 Ashbury Lane (1/2)", "81200.00"),
    ("617 Red Horse Lane", "85900.00"),
    ("760 Lake Edward Drive", "85900.00"),
    ("5817 West Hastings Arch", "87800.00"),
    ("5819 West Hastings Arch", "85900.00"),
    ("5800 West Hastings Court", "85900.00"),
    ("5808 West Hastings Arch", "93000.00"),
    ("5538 New Colony Drive", "105600.00"),
    ("109 Pennsylvania Ave Warehouse", "338300.00"),
]
PART5_ITEMS = [("1613 Clark Ave (OH)", "55100.00")]


def dump_fields(pdf_path: Path):
    reader = PdfReader(str(pdf_path))
    fields = {}  # field name -> value
    if reader.get_fields():
        for name, field in reader.get_fields().items():
            fields[name] = field.get("/V", "")
    return fields


def save_field_dump(fields: dict):
    with FIELDS_DUMP.open("w", encoding="utf-8") as f:
        if not fields:
            f.write("No AcroForm form fields detected. Falling back to overlay method.\n")
        else:
            for k, v in sorted(fields.items()):
                f.write(f"{k} = {v}\n")


def fill_fields(pdf_path: Path, data_map: dict):
    reader = PdfReader(str(pdf_path))
    fields = reader.get_fields()
    if not fields:
        return False  # signal no interactive fields

    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page)

    # Update using the actual form fields on the first page
    writer.update_page_form_field_values(writer.pages[0], data_map)

    with OUTPUT_FILLED.open("wb") as out:
        writer.write(out)
    return True


def overlay_text(original_pdf: Path, output_pdf: Path):
    # Create a temporary overlay PDF with text placed approximately.
    overlay_path = original_pdf.parent / "cc1670-overlay.pdf"
    c = canvas.Canvas(str(overlay_path), pagesize=letter)
    # Coordinates tuned to align with CC-1670 tables (letter size, portrait).
    # Part 1 (Page 1 table)
    x_desc = 1.1 * inch       # description column in Part 1 table
    x_val = 6.6 * inch        # value column, right-aligned
    y_start_part1 = 8.95 * inch  # first row under "DESCRIPTION OF PROPERTY" in Part 1
    line_height = 0.24 * inch

    c.setFont("Helvetica", 9)
    # Header: decedent name and dates near top of page 1
    c.drawString(2.3 * inch, 10.85 * inch, "Sarah Jane Russell")
    c.drawString(4.6 * inch, 10.6 * inch, "2012-11-07")   # qualification date
    c.drawString(4.6 * inch, 10.3 * inch, "2012-10-06")   # date of death
    c.drawString(2.3 * inch, 10.35 * inch, "Virginia Beach Circuit Court")

    # Part 1 items into table rows
    y = y_start_part1
    for desc, val in PART1_ITEMS:
        c.drawString(x_desc, y, desc)
        c.drawRightString(x_val, y, val)
        y -= line_height

    # Part 4 – Virginia real estate on Page 2 table
    c.showPage()
    c.setFont("Helvetica", 9)
    x_desc_4 = 1.1 * inch
    x_val_4 = 6.6 * inch
    y_start_part4 = 8.95 * inch
    y = y_start_part4
    for desc, val in PART4_ITEMS:
        c.drawString(x_desc_4, y, desc)
        c.drawRightString(x_val_4, y, val)
        y -= line_height
    # Part 4 total line just beneath last row
    c.drawRightString(x_val_4, y - 0.2 * inch, "1,424,000.00")

    # Part 5 – Non-Virginia real estate on Page 3 table
    c.showPage()
    c.setFont("Helvetica", 9)
    x_desc_5 = 1.1 * inch
    x_val_5 = 6.6 * inch
    y_start_part5 = 8.95 * inch
    y = y_start_part5
    for desc, val in PART5_ITEMS:
        c.drawString(x_desc_5, y, desc)
        c.drawRightString(x_val_5, y, val)
        y -= line_height
    c.drawRightString(x_val_5, y - 0.2 * inch, "55,100.00")

    c.save()

    # Merge original and overlay (three pages overlay). If original has more pages, replicate.
    overlay_reader = PdfReader(str(overlay_path))
    base_reader = PdfReader(str(original_pdf))
    writer = PdfWriter()

    for i, page in enumerate(base_reader.pages):
        # If overlay has a corresponding page, merge
        if i < len(overlay_reader.pages):
            page.merge_page(overlay_reader.pages[i])
        writer.add_page(page)

    with output_pdf.open("wb") as out:
        writer.write(out)


def main():
    if not PDF_PATH.exists():
        print(f"PDF not found: {PDF_PATH}")
        sys.exit(1)

    fields = dump_fields(PDF_PATH)
    save_field_dump(fields)

    # Always try to fill known fields; if anything goes wrong, fall back to overlay.
    try:
        if fill_fields(PDF_PATH, DATA_MAP):
            print(f"Filled form fields written to: {OUTPUT_FILLED}")
            return
    except Exception as e:
        print(f"Form-field fill failed ({e}); falling back to overlay.")

    print("Creating overlay version with printed values.")
    overlay_text(PDF_PATH, OUTPUT_FILLED)
    print(f"Overlay filled PDF written to: {OUTPUT_FILLED}")

if __name__ == "__main__":
    main()
