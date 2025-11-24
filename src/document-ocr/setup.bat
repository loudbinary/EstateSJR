@echo off
REM Setup script for Document OCR Processor

echo ========================================
echo Estate Document OCR Processor - Setup
echo ========================================
echo.

REM Check Python installation
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/downloads/
    pause
    exit /b 1
)
python --version
echo.

REM Check Tesseract installation
echo Checking Tesseract OCR installation...
if exist "C:\Program Files\Tesseract-OCR\tesseract.exe" (
    echo Found: C:\Program Files\Tesseract-OCR\tesseract.exe
) else (
    echo WARNING: Tesseract not found at default location
    echo Please install from: https://github.com/UB-Mannheim/tesseract/wiki
    echo Or specify path with --tesseract-cmd when running
)
echo.

REM Install Python dependencies
echo Installing Python dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To test the OCR processor:
echo   python process_documents.py --dry-run --max-files 5
echo.
echo To process all documents:
echo   python process_documents.py
echo.
pause
