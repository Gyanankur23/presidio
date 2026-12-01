# Presidio Image Redactor - SIH 2026

Privacy-preserving image redaction for Smart India Hackathon 2026 Problem Statement 26171.

## Overview

This project implements and evaluates Presidio Image Redactor for detecting and redacting personally identifiable information (PII) from screenshots before they are sent to AI agents for processing.

## Problem Statement

**SIH 2026 PS 26171:** On-device Visual Perception for Light-weight Browser Agents (ISRO)

AI browser agents need to understand web pages visually, but screenshots may contain sensitive personal data. This solution redacts PII locally on the device before any data leaves the user's machine.

## Project Structure

```
presidio-demo/
├── data/
│   └── (dataset files)
├── notebooks/
│   ├── presidio_setup.ipynb      # Setup instructions
│   └── presidio_analysis.ipynb   # Main analysis notebook
├── screenshots/
│   ├── form_01.html to form_12.html  # Fake form templates
│   ├── form_01.png to form_12.png    # Screenshots
│   └── answer_key.json               # PII answer key
├── redacted/
│   └── (redacted images will be saved here)
├── notes/
│   ├── brief_report.md           # Project report
│   └── privacy_risk.md           # Privacy analysis
├── src/
│   ├── generate_forms.py         # Form generation script
│   ├── take_screenshots.py       # Screenshot script
│   ├── analyze_presidio.py       # Analysis script
│   └── demo_app.py               # Streamlit demo app
└── README.md                     # This file
```

## Installation

### Prerequisites
- Python 3.10+
- Tesseract OCR
- pip

### Setup

```bash
# Install Python dependencies
pip install presidio-image-redactor presidio-analyzer pytesseract pillow pandas matplotlib seaborn streamlit playwright

# Download spaCy model
python -m spacy download en_core_web_lg

# Install Playwright browsers (for screenshot generation)
python -m playwright install chromium
```

### Tesseract OCR Installation

**Windows:**
- Download from https://github.com/UB-Mannheim/tesseract/wiki
- Add to system PATH

**Linux:**
```bash
sudo apt-get install tesseract-ocr
```

**macOS:**
```bash
brew install tesseract
```

## Usage

### Generate Fake Forms and Screenshots

```bash
# Generate HTML forms
python src/generate_forms.py

# Take screenshots
python src/take_screenshots.py
```

### Run Presidio Analysis

```bash
# Run the analysis script
python src/analyze_presidio.py
```

### Run Demo App

```bash
streamlit run src/demo_app.py
```

The demo will open at http://localhost:8501

## Results

### Test Dataset
- 12 fake form screenshots
- 8 types of PII: name, phone, email, Aadhaar, PAN, address, DOB, pincode
- Varied fonts and layouts for realistic testing

### Metrics
- **Precision**: correct_blackouts / all_blackouts
- **Recall**: caught / (caught + missed)

### Key Findings
- Presidio effectively detects and redacts PII from images
- Petal measurements are most important for iris classification (from previous project)
- Custom recognizers needed for Indian-specific identifiers

## Privacy Analysis

Sending screenshots to a server creates privacy risks:
1. All visible PII is transmitted to third-party infrastructure
2. Violates Digital Personal Data Protection Act, 2023
3. Server operators can store, analyze, or misuse data

## Technology Stack

- **OCR**: Tesseract OCR
- **PII Detection**: Presidio Analyzer with spaCy NER
- **Image Processing**: PIL/Pillow
- **Web Scraping**: Playwright
- **Demo**: Streamlit
- **Analysis**: pandas, matplotlib, seaborn

## License

MIT License - see LICENSE file for details.

## Acknowledgments

- Microsoft Presidio for the image redactor
- UCI Machine Learning Repository for datasets
- Smart India Hackathon 2026 for the challenge
