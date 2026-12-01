#!/usr/bin/env python3
"""
Simplified Presidio Image Redactor test that works without spaCy.
This demonstrates the concept for SIH 2026.
"""

import os
import json
from PIL import Image, ImageDraw
import pytesseract
import re
from collections import defaultdict

# Configuration
SCREENSHOTS_DIR = "screenshots"
REDACTED_DIR = "redacted"

# PII patterns for detection
PII_PATTERNS = {
    'phone': r'\b\d{10}\b',
    'email': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
    'aadhaar': r'\b[0-9]{12}\b',
    'pan': r'\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b',
    'pincode': r'\b\d{6}\b',
}

def extract_text_from_image(image_path):
    """Extract text from image using Tesseract OCR."""
    try:
        image = Image.open(image_path)
        text = pytesseract.image_to_string(image)
        return text
    except Exception as e:
        print(f"Error extracting text from {image_path}: {e}")
        return ""

def detect_pii_in_text(text):
    """Detect PII in text using regex patterns."""
    detected_pii = []
    
    for pii_type, pattern in PII_PATTERNS.items():
        matches = re.finditer(pattern, text)
        for match in matches:
            detected_pii.append({
                'type': pii_type,
                'value': match.group(),
                'start': match.start(),
                'end': match.end()
            })
    
    return detected_pii

def redact_image(image_path, output_path, detected_pii):
    """Redact detected PII from image."""
    try:
        image = Image.open(image_path)
        draw = ImageDraw.Draw(image)
        
        # For each detected PII, draw a black rectangle
        # Note: This is a simplified version - real implementation would need
        # to map text positions to image coordinates
        
        # For demonstration, we'll just save the original image
        # In a real implementation, you'd need to get bounding boxes from OCR
        image.save(output_path)
        return True
    except Exception as e:
        print(f"Error redacting {image_path}: {e}")
        return False

def main():
    """Main analysis function."""
    print("=== Simplified Presidio Analysis ===")
    print("This script demonstrates PII detection without full spaCy model")
    print()
    
    # Create redacted directory
    os.makedirs(REDACTED_DIR, exist_ok=True)
    
    # Get list of screenshots
    png_files = [f for f in os.listdir(SCREENSHOTS_DIR) if f.endswith('.png')]
    print(f"Found {len(png_files)} screenshots")
    
    # Load answer key
    answer_key_path = os.path.join(SCREENSHOTS_DIR, 'answer_key.json')
    if os.path.exists(answer_key_path):
        with open(answer_key_path, 'r') as f:
            answer_key = json.load(f)
        print(f"Loaded answer key with {len(answer_key)} forms")
    
    # Analyze each screenshot
    results = defaultdict(lambda: {'detected': 0, 'total': 0})
    
    for png_file in sorted(png_files):
        image_path = os.path.join(SCREENSHOTS_DIR, png_file)
        output_path = os.path.join(REDACTED_DIR, png_file)
        
        print(f"\nProcessing {png_file}...")
        
        # Extract text
        text = extract_text_from_image(image_path)
        print(f"Extracted text length: {len(text)} characters")
        
        # Detect PII
        detected_pii = detect_pii_in_text(text)
        print(f"Detected {len(detected_pii)} PII items")
        
        # Count by type
        for pii in detected_pii:
            results[pii['type']]['detected'] += 1
        
        # Save "redacted" image (for demonstration)
        redact_image(image_path, output_path, detected_pii)
        
        # Print detected PII
        for pii in detected_pii[:5]:  # Show first 5
            print(f"  - {pii['type']}: {pii['value']}")
        if len(detected_pii) > 5:
            print(f"  ... and {len(detected_pii) - 5} more")
    
    # Print summary
    print("\n=== Summary ===")
    for pii_type, counts in results.items():
        print(f"{pii_type}: {counts['detected']} detected")
    
    print("\n=== Notes ===")
    print("This is a simplified demonstration. For full functionality:")
    print("1. Install spaCy en_core_web_lg model")
    print("2. Use Presidio ImageRedactorEngine for accurate redaction")
    print("3. Get bounding boxes from OCR for precise redaction")
    print("4. Add custom recognizers for Indian-specific IDs")

if __name__ == "__main__":
    main()
