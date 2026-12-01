#!/usr/bin/env python3
"""
Simple demo script that doesn't require virtual environment.
"""

import os
import sys

# Add the src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

print("=== Presidio Image Redactor Demo ===")
print("This demo shows the concept for SIH 2026 PS 26171")
print()

# Simulate the demo
print("1. Upload an image with PII")
print("2. Click 'Redact PII' to see the result")
print("3. Download the redacted image")
print()

print("Available test images in screenshots/:")
screenshots_dir = os.path.join(os.path.dirname(__file__), 'screenshots')
if os.path.exists(screenshots_dir):
    png_files = [f for f in os.listdir(screenshots_dir) if f.endswith('.png')]
    for i, png_file in enumerate(png_files[:5], 1):
        print(f"   {i}. {png_file}")
    if len(png_files) > 5:
        print(f"   ... and {len(png_files) - 5} more")

print()
print("To run the full Streamlit demo:")
print("1. Install dependencies: pip install streamlit pandas pillow")
print("2. Run: streamlit run src/demo_app.py")
print("3. Open http://localhost:8501 in your browser")
print()
print("Demo ready!")
