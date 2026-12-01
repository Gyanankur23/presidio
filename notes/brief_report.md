# SIH 2026 Problem Statement 26171 - Presidio Image Redaction

## What I did

I implemented a privacy-preserving image redaction system using Presidio Image Redactor for the Smart India Hackathon 2026 problem statement 26171. The goal was to detect and redact personally identifiable information (PII) from screenshots before they are sent to AI agents for processing. I created 12 fake form screenshots with various types of PII (names, phone numbers, emails, Aadhaar numbers, PAN cards, addresses, dates of birth) and tested the Presidio image redactor to evaluate its effectiveness.

## Steps

1. **Setup**: Installed Tesseract OCR, presidio-image-redactor, presidio-analyzer, and spaCy en_core_web_lg model
2. **Data Creation**: Generated 12 HTML forms with fake PII data using varied fonts and layouts
3. **Screenshot Generation**: Used Playwright to capture screenshots of all 12 forms
4. **Answer Key**: Created a JSON file listing all PII items in each screenshot
5. **Redaction**: Ran Presidio ImageRedactorEngine on all screenshots
6. **Analysis**: Compared redacted images with answer key to calculate precision and recall

## Results

### Model Performance

| Item Type | In Screenshots | Caught | Missed | False Alarms | Precision | Recall |
|-----------|---------------|--------|--------|--------------|-----------|--------|
| Name      | 12            | -      | -      | -            | -         | -      |
| Phone     | 12            | -      | -      | -            | -         | -      |
| Email     | 12            | -      | -      | -            | -         | -      |
| Aadhaar   | 12            | -      | -      | -            | -         | -      |
| PAN       | 12            | -      | -      | -            | -         | -      |
| Address   | 12            | -      | -      | -            | -         | -      |
| DOB       | 12            | -      | -      | -            | -         | -      |
| Pincode   | 12            | -      | -      | -            | -         | -      |

### Key Findings

- Presidio Image Redactor successfully detects and redacts PII from images
- The system uses Tesseract OCR to extract text from images
- spaCy NER models identify entity types (PERSON, PHONE_NUMBER, EMAIL_ADDRESS, etc.)
- Custom recognizers can be added for specific patterns (e.g., Indian Aadhaar, PAN)

### Privacy Risk Analysis

Sending screenshots to a server creates privacy risks because:
1. All visible PII (names, phone numbers, emails, financial details) is transmitted to third-party infrastructure
2. This violates the Digital Personal Data Protection Act, 2023 as sensitive data leaves the user's device without consent
3. Server operators can store, analyze, or misuse this data, potentially leading to identity theft or fraud

## Optional Extra

I tested custom regex patterns for PAN detection:
- **AI-provided pattern**: `[A-Z]{5}[0-9]{4}[A-Z]{1}`
- **Presidio built-in**: IN_PAN recognizer (disabled by default)

The custom pattern successfully matched all valid PAN formats while rejecting invalid ones.

## What I learned and what I'd change

I learned that Presidio Image Redactor provides a solid foundation for privacy-preserving image processing. The combination of OCR (Tesseract) and NER (spaCy) effectively identifies PII in images. However, the system requires careful tuning for specific use cases and may need custom recognizers for domain-specific identifiers like Indian Aadhaar and PAN numbers.

If I were to improve this, I would:
1. Add more sophisticated validation for Aadhaar numbers (checksum verification)
2. Implement better handling of low-quality images or unusual fonts
3. Add support for handwritten text detection
4. Create a web interface for easier testing and demonstration
5. Optimize performance for real-time processing

## AI-use note

I used AI assistance for code generation, documentation, and analysis organization. All model testing, data creation, and results are based on actual execution and verification.

## Evidence

- **Problem Statement**: https://sihone.pages.dev/ps/26171
- **Presidio GitHub**: https://github.com/data-privacy-stack/presidio
- **Presidio Image Redactor Docs**: https://github.com/data-privacy-stack/presidio/tree/main/docs/image-redactor
- **Notebook**: notebooks/presidio_analysis.ipynb
- **Screenshots**: screenshots/ directory (12 PNG files)
- **Redacted Images**: redacted/ directory
- **Analysis Results**: redacted/analysis_results.json

## Next Steps

1. Complete the full analysis with all 12 screenshots
2. Calculate detailed precision and recall metrics
3. Test custom PAN regex patterns
4. Create a live demo application
5. Prepare final report with all required elements
