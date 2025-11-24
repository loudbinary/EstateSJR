"""OCR text extraction from PDFs and images"""
import io
from pathlib import Path
from typing import Optional
import logging

try:
    import pytesseract
    from PIL import Image
    import pdfplumber
    from pdf2image import convert_from_path
except ImportError as e:
    print(f"Missing dependency: {e}")
    print("Please install requirements: pip install -r requirements.txt")
    raise

from config import TESSERACT_CONFIG

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class OCRExtractor:
    """Extract text from PDF and image files using OCR"""

    def __init__(self, tesseract_cmd: Optional[str] = None):
        """
        Initialize OCR extractor

        Args:
            tesseract_cmd: Path to tesseract executable (optional)
                          e.g., r'C:\Program Files\Tesseract-OCR\tesseract.exe'
        """
        if tesseract_cmd:
            pytesseract.pytesseract.tesseract_cmd = tesseract_cmd

    def extract_from_pdf(self, pdf_path: Path) -> str:
        """
        Extract text from PDF using both embedded text and OCR

        Args:
            pdf_path: Path to PDF file

        Returns:
            Extracted text
        """
        text_parts = []

        # First try to extract embedded text (faster)
        try:
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text_parts.append(page_text)
        except Exception as e:
            logger.warning(f"Failed to extract embedded text from {pdf_path.name}: {e}")

        # If no text extracted, or minimal text, use OCR
        combined_text = "\n".join(text_parts)
        if len(combined_text.strip()) < 50:  # Threshold for "minimal text"
            logger.info(f"Using OCR for {pdf_path.name} (embedded text insufficient)")
            try:
                ocr_text = self._ocr_pdf_pages(pdf_path)
                if len(ocr_text) > len(combined_text):
                    combined_text = ocr_text
            except Exception as e:
                logger.error(f"OCR failed for {pdf_path.name}: {e}")

        return combined_text

    def _ocr_pdf_pages(self, pdf_path: Path, max_pages: int = 3) -> str:
        """
        Perform OCR on PDF pages by converting to images

        Args:
            pdf_path: Path to PDF file
            max_pages: Maximum number of pages to OCR (first N pages)

        Returns:
            OCR extracted text
        """
        text_parts = []

        try:
            # Convert PDF to images (first few pages only)
            images = convert_from_path(
                pdf_path,
                first_page=1,
                last_page=max_pages,
                dpi=300,
                fmt='jpeg'
            )

            for i, image in enumerate(images, 1):
                logger.debug(f"OCR page {i} of {pdf_path.name}")
                page_text = pytesseract.image_to_string(image, config=TESSERACT_CONFIG)
                text_parts.append(page_text)

        except Exception as e:
            logger.error(f"Failed to convert PDF to images: {e}")
            raise

        return "\n".join(text_parts)

    def extract_from_image(self, image_path: Path) -> str:
        """
        Extract text from image file using OCR

        Args:
            image_path: Path to image file (PNG, JPG, JPEG)

        Returns:
            Extracted text
        """
        try:
            image = Image.open(image_path)

            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')

            # Perform OCR
            text = pytesseract.image_to_string(image, config=TESSERACT_CONFIG)
            return text

        except Exception as e:
            logger.error(f"Failed to extract text from {image_path.name}: {e}")
            return ""

    def extract_text(self, file_path: Path) -> str:
        """
        Extract text from any supported file type

        Args:
            file_path: Path to file (PDF or image)

        Returns:
            Extracted text
        """
        suffix = file_path.suffix.lower()

        if suffix == '.pdf':
            return self.extract_from_pdf(file_path)
        elif suffix in {'.png', '.jpg', '.jpeg'}:
            return self.extract_from_image(file_path)
        else:
            logger.warning(f"Unsupported file type: {suffix}")
            return ""


if __name__ == "__main__":
    # Test the extractor
    import sys

    if len(sys.argv) > 1:
        test_file = Path(sys.argv[1])
        if test_file.exists():
            extractor = OCRExtractor()
            text = extractor.extract_text(test_file)
            print(f"\n{'='*60}")
            print(f"Extracted text from: {test_file.name}")
            print(f"{'='*60}")
            print(text)
        else:
            print(f"File not found: {test_file}")
    else:
        print("Usage: python ocr_extractor.py <file_path>")
