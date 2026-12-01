#!/usr/bin/env python3
"""
Presidio Image Redactor Analysis Script
Runs the image redactor on screenshots and analyzes results.
"""

import os
import json
import pandas as pd
from PIL import Image
from collections import defaultdict
import re

# Configuration
SCREENSHOTS_DIR = "screenshots"
REDACTED_DIR = "redacted"
ANSWER_KEY_FILE = "screenshots/answer_key.json"

# Item types to track
ITEM_TYPES = ["name", "phone", "email", "aadhaar", "pan", "address", "dob", "pincode"]

def load_answer_key():
    """Load the answer key with all PII items."""
    with open(ANSWER_KEY_FILE, 'r') as f:
        return json.load(f)

def get_item_type(field_name):
    """Map field names to item types."""
    field_mapping = {
        'full_name': 'name',
        'first_name': 'name',
        'last_name': 'name',
        'phone': 'phone',
        'email': 'email',
        'aadhaar': 'aadhaar',
        'pan': 'pan',
        'address': 'address',
        'city': 'address',
        'state': 'address',
        'pincode': 'pincode',
        'dob': 'dob',
    }
    return field_mapping.get(field_name, 'unknown')

def extract_pii_from_answer_key(answer_key):
    """Extract all PII items from answer key."""
    pii_items = []
    
    for form in answer_key:
        form_num = form['form_number']
        filename = form['filename']
        
        # Extract all PII fields
        for field, value in form.items():
            if field in ['filename', 'form_number', 'template']:
                continue
            
            item_type = get_item_type(field)
            if item_type != 'unknown':
                pii_items.append({
                    'form_number': form_num,
                    'filename': filename,
                    'item_type': item_type,
                    'value': str(value),
                    'field': field
                })
    
    return pii_items

def run_presidio_redaction(image_path, output_path):
    """Run Presidio image redactor on a single image."""
    try:
        from presidio_image_redactor import ImageRedactorEngine
        
        engine = ImageRedactorEngine()
        image = Image.open(image_path)
        redacted_image = engine.redact(image)
        redacted_image.save(output_path)
        return True
    except Exception as e:
        print(f"Error redacting {image_path}: {e}")
        return False

def analyze_results(pii_items, redacted_images):
    """Analyze redaction results against answer key."""
    # This is a simplified analysis - in practice, you'd need to:
    # 1. OCR the redacted images to see what was blacked out
    # 2. Compare with the answer key
    # 3. Count caught, missed, and false alarms
    
    results = defaultdict(lambda: {'caught': 0, 'missed': 0, 'false_alarms': 0})
    
    # For now, we'll create a placeholder analysis
    # In a real implementation, you'd OCR the redacted images
    # and check if each PII item was redacted
    
    print("Analysis framework ready")
    print(f"Total PII items in answer key: {len(pii_items)}")
    print(f"Item types: {ITEM_TYPES}")
    print("\nTo complete analysis:")
    print("1. OCR each redacted image")
    print("2. Check if each PII item from answer key was redacted")
    print("3. Count false alarms (non-PII text that was redacted)")
    print("4. Calculate precision and recall for each item type")
    
    return results

def main():
    """Main analysis function."""
    print("=== Presidio Image Redactor Analysis ===")
    
    # Load answer key
    answer_key = load_answer_key()
    print(f"Loaded {len(answer_key)} forms from answer key")
    
    # Extract PII items
    pii_items = extract_pii_from_answer_key(answer_key)
    print(f"Extracted {len(pii_items)} PII items")
    
    # Create redacted directory
    os.makedirs(REDACTED_DIR, exist_ok=True)
    
    # Get list of screenshots
    png_files = [f for f in os.listdir(SCREENSHOTS_DIR) if f.endswith('.png')]
    print(f"Found {len(png_files)} screenshots")
    
    # Run redaction on each screenshot
    redacted_images = []
    for png_file in sorted(png_files):
        image_path = os.path.join(SCREENSHOTS_DIR, png_file)
        output_path = os.path.join(REDACTED_DIR, png_file)
        
        print(f"Processing {png_file}...")
        if run_presidio_redaction(image_path, output_path):
            redacted_images.append(output_path)
            print(f"  Saved to {output_path}")
        else:
            print(f"  Failed to process {png_file}")
    
    # Analyze results
    results = analyze_results(pii_items, redacted_images)
    
    # Save results
    results_file = os.path.join(REDACTED_DIR, 'analysis_results.json')
    with open(results_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\nAnalysis results saved to {results_file}")
    print("\n=== Analysis Complete ===")

if __name__ == "__main__":
    main()
