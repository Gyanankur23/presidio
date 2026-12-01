#!/usr/bin/env python3
"""
Test Presidio Image Redactor on the generated screenshots.
"""

import os
import json
from PIL import Image
from presidio_image_redactor import ImageRedactorEngine
import pytesseract

# Check if Tesseract is installed
try:
    pytesseract.get_tesseract_version()
    print("Tesseract OCR is installed")
except Exception as e:
    print(f"Tesseract OCR error: {e}")
    print("Please install Tesseract OCR")
    exit(1)

# Initialize the engine
print("Initializing ImageRedactorEngine...")
try:
    engine = ImageRedactorEngine()
    print("Engine initialized successfully")
except Exception as e:
    print(f"Error initializing engine: {e}")
    print("Please ensure presidio-image-redactor and en_core_web_lg are installed")
    exit(1)

# Load answer key
with open('screenshots/answer_key.json', 'r') as f:
    answer_key = json.load(f)

print(f"Loaded answer key with {len(answer_key)} forms")

# Test on first screenshot
screenshots_dir = 'screenshots'
redacted_dir = 'redacted'
os.makedirs(redacted_dir, exist_ok=True)

png_files = [f for f in os.listdir(screenshots_dir) if f.endswith('.png')]
print(f"Found {len(png_files)} screenshots to process")

if png_files:
    # Test on first image
    test_image_path = os.path.join(screenshots_dir, png_files[0])
    print(f"\nTesting on {png_files[0]}...")
    
    image = Image.open(test_image_path)
    print(f"Image size: {image.size}")
    
    # Redact the image
    redacted_image = engine.redact(image)
    
    # Save redacted image
    output_path = os.path.join(redacted_dir, png_files[0])
    redacted_image.save(output_path)
    print(f"Redacted image saved to {output_path}")
    
    print("\n=== Test Complete ===")
    print("If this worked, run the full analysis script")
