"""Main script to process and rename documents using OCR"""
import sys
import argparse
from pathlib import Path
from typing import List, Optional
import logging
from tqdm import tqdm
import json

from config import STAGING_DIR, SUPPORTED_EXTENSIONS, DRY_RUN
from ocr_extractor import OCRExtractor
from info_extractor import InfoExtractor
from file_renamer import FileRenamer

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class DocumentProcessor:
    """Main document processing orchestrator"""

    def __init__(
        self,
        tesseract_cmd: Optional[str] = None,
        dry_run: bool = False
    ):
        """
        Initialize document processor

        Args:
            tesseract_cmd: Path to tesseract executable (optional)
            dry_run: If True, preview changes without renaming
        """
        self.ocr_extractor = OCRExtractor(tesseract_cmd)
        self.info_extractor = InfoExtractor()
        self.file_renamer = FileRenamer(dry_run)
        self.dry_run = dry_run

        self.stats = {
            'processed': 0,
            'renamed': 0,
            'skipped': 0,
            'errors': 0,
            'no_date_found': 0
        }

    def find_files(
        self,
        directory: Path,
        recursive: bool = True,
        extensions: Optional[set] = None
    ) -> List[Path]:
        """
        Find all processable files in directory

        Args:
            directory: Directory to search
            recursive: Search subdirectories
            extensions: Set of file extensions to include (default: SUPPORTED_EXTENSIONS)

        Returns:
            List of file paths
        """
        if extensions is None:
            extensions = SUPPORTED_EXTENSIONS

        files = []

        if recursive:
            for ext in extensions:
                files.extend(directory.rglob(f'*{ext}'))
        else:
            for ext in extensions:
                files.extend(directory.glob(f'*{ext}'))

        # Filter out files that already have date prefix
        # (optional - comment out if you want to reprocess all)
        # files = [f for f in files if not re.match(r'^\d{4}-\d{2}-\d{2}', f.name)]

        return sorted(files)

    def process_file(self, file_path: Path) -> dict:
        """
        Process a single file

        Args:
            file_path: Path to file

        Returns:
            Dictionary with processing results
        """
        result = {
            'original_path': str(file_path),
            'success': False,
            'new_path': None,
            'extracted_info': None,
            'error': None
        }

        try:
            logger.info(f"Processing: {file_path.name}")

            # Extract text using OCR
            text = self.ocr_extractor.extract_text(file_path)

            if not text or len(text.strip()) < 10:
                logger.warning(f"Insufficient text extracted from {file_path.name}")
                self.stats['errors'] += 1
                result['error'] = "Insufficient text extracted"
                return result

            # Extract information from text
            extracted_info = self.info_extractor.extract_all_info(text)
            result['extracted_info'] = {
                'best_date': str(extracted_info['best_date']) if extracted_info['best_date'] else None,
                'vendors': extracted_info['vendors'],
                'account_numbers': extracted_info['account_numbers'],
                'property': extracted_info['property'],
                'doc_type': extracted_info['doc_type']
            }

            # Track files without dates
            if not extracted_info['best_date']:
                self.stats['no_date_found'] += 1

            # Rename file
            new_path = self.file_renamer.rename_file(file_path, extracted_info)

            if new_path:
                result['new_path'] = str(new_path)
                result['success'] = True
                self.stats['renamed'] += 1
            else:
                self.stats['skipped'] += 1

            self.stats['processed'] += 1

        except Exception as e:
            logger.error(f"Error processing {file_path.name}: {e}", exc_info=True)
            result['error'] = str(e)
            self.stats['errors'] += 1

        return result

    def process_directory(
        self,
        directory: Path,
        recursive: bool = True,
        max_files: Optional[int] = None
    ) -> List[dict]:
        """
        Process all files in directory

        Args:
            directory: Directory to process
            recursive: Search subdirectories
            max_files: Maximum number of files to process (for testing)

        Returns:
            List of processing results
        """
        logger.info(f"Scanning directory: {directory}")

        files = self.find_files(directory, recursive)

        if max_files:
            files = files[:max_files]

        logger.info(f"Found {len(files)} files to process")

        results = []

        # Process files with progress bar
        for file_path in tqdm(files, desc="Processing documents"):
            result = self.process_file(file_path)
            results.append(result)

        return results

    def print_summary(self):
        """Print processing summary"""
        print("\n" + "="*60)
        print("PROCESSING SUMMARY")
        print("="*60)
        print(f"Total Processed:     {self.stats['processed']}")
        print(f"Successfully Renamed: {self.stats['renamed']}")
        print(f"Skipped:             {self.stats['skipped']}")
        print(f"Errors:              {self.stats['errors']}")
        print(f"No Date Found:       {self.stats['no_date_found']}")
        print("="*60)

    def save_results(self, results: List[dict], output_file: Path):
        """
        Save processing results to JSON file

        Args:
            results: List of processing results
            output_file: Path to output JSON file
        """
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump({
                'stats': self.stats,
                'results': results
            }, f, indent=2, ensure_ascii=False)

        logger.info(f"Results saved to: {output_file}")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='OCR-based document processor and renamer for estate documents'
    )
    parser.add_argument(
        'directory',
        type=str,
        nargs='?',
        default=str(STAGING_DIR),
        help='Directory to process (default: MISSING-DOCS-STAGING)'
    )
    parser.add_argument(
        '--tesseract-cmd',
        type=str,
        help='Path to tesseract executable'
    )
    parser.add_argument(
        '--dry-run',
        action='store_true',
        default=DRY_RUN,
        help='Preview changes without renaming files'
    )
    parser.add_argument(
        '--no-recursive',
        action='store_true',
        help='Do not search subdirectories'
    )
    parser.add_argument(
        '--max-files',
        type=int,
        help='Maximum number of files to process (for testing)'
    )
    parser.add_argument(
        '--output',
        type=str,
        default='processing_results.json',
        help='Output file for processing results'
    )

    args = parser.parse_args()

    # Validate directory
    directory = Path(args.directory)
    if not directory.exists():
        logger.error(f"Directory not found: {directory}")
        sys.exit(1)

    # Initialize processor
    processor = DocumentProcessor(
        tesseract_cmd=args.tesseract_cmd,
        dry_run=args.dry_run
    )

    # Process directory
    logger.info(f"Starting document processing...")
    if args.dry_run:
        logger.info("DRY RUN MODE - No files will be renamed")

    results = processor.process_directory(
        directory,
        recursive=not args.no_recursive,
        max_files=args.max_files
    )

    # Print summary
    processor.print_summary()

    # Save results
    output_file = Path(args.output)
    processor.save_results(results, output_file)


if __name__ == "__main__":
    main()
