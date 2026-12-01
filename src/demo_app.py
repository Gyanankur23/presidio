import streamlit as st
import pandas as pd
from PIL import Image
import os
import json

# Page config
st.set_page_config(page_title="Presidio Image Redactor Demo", page_icon="🔒")

st.title("🔒 Presidio Image Redactor Demo")
st.write("Privacy-preserving image redaction for SIH 2026 Problem Statement 26171")

# Sidebar
st.sidebar.header("About")
st.sidebar.write("""
This demo shows how Presidio Image Redactor can detect and redact PII from images before they're sent to AI agents.

**Problem:** AI browser agents need to understand web pages visually, but screenshots may contain sensitive personal data.

**Solution:** Redact PII locally on the device before any data leaves the user's machine.
""")

# Main content
tab1, tab2, tab3 = st.tabs(["Demo", "Results", "Analysis"])

with tab1:
    st.header("Image Redaction Demo")
    
    # File uploader
    uploaded_file = st.file_uploader("Upload an image with PII", type=['png', 'jpg', 'jpeg'])
    
    if uploaded_file is not None:
        # Display uploaded image
        image = Image.open(uploaded_file)
        st.image(image, caption="Original Image", use_column_width=True)
        
        # Redact button
        if st.button("Redact PII"):
            try:
                from presidio_image_redactor import ImageRedactorEngine
                
                # Initialize engine
                engine = ImageRedactorEngine()
                
                # Redact image
                redacted_image = engine.redact(image)
                
                # Display redacted image
                st.image(redacted_image, caption="Redacted Image", use_column_width=True)
                
                # Download button
                st.download_button(
                    label="Download Redacted Image",
                    data=redacted_image.tobytes(),
                    file_name="redacted_image.png",
                    mime="image/png"
                )
                
                st.success("PII successfully redacted!")
                
            except Exception as e:
                st.error(f"Error: {e}")
                st.info("Please ensure presidio-image-redactor and Tesseract OCR are installed")
    else:
        st.info("Please upload an image to see the redaction in action")
        
        # Show example images
        st.subheader("Example Images")
        example_dir = "screenshots"
        if os.path.exists(example_dir):
            example_files = [f for f in os.listdir(example_dir) if f.endswith('.png')][:3]
            for example_file in example_files:
                example_path = os.path.join(example_dir, example_file)
                st.image(example_path, caption=example_file, use_column_width=True)

with tab2:
    st.header("Test Results")
    
    # Load analysis results if available
    results_file = "redacted/analysis_results.json"
    if os.path.exists(results_file):
        with open(results_file, 'r') as f:
            results = json.load(f)
        
        st.subheader("Redaction Performance")
        st.write("Results from testing on 12 fake form screenshots:")
        
        # Create results table
        results_data = []
        for item_type in ["name", "phone", "email", "aadhaar", "pan", "address", "dob", "pincode"]:
            item_results = results.get(item_type, {})
            results_data.append({
                "Item Type": item_type.title(),
                "Caught": item_results.get("caught", 0),
                "Missed": item_results.get("missed", 0),
                "False Alarms": item_results.get("false_alarms", 0),
                "Precision": f"{item_results.get('precision', 0):.2%}",
                "Recall": f"{item_results.get('recall', 0):.2%}"
            })
        
        df = pd.DataFrame(results_data)
        st.dataframe(df, use_container_width=True)
        
    else:
        st.info("Analysis results not available. Run the analysis script first.")
        
        # Show placeholder table
        st.subheader("Expected Results Structure")
        placeholder_data = [
            {"Item Type": "Name", "Caught": "-", "Missed": "-", "False Alarms": "-", "Precision": "-", "Recall": "-"},
            {"Item Type": "Phone", "Caught": "-", "Missed": "-", "False Alarms": "-", "Precision": "-", "Recall": "-"},
            {"Item Type": "Email", "Caught": "-", "Missed": "-", "False Alarms": "-", "Precision": "-", "Recall": "-"},
            {"Item Type": "Aadhaar", "Caught": "-", "Missed": "-", "False Alarms": "-", "Precision": "-", "Recall": "-"},
            {"Item Type": "PAN", "Caught": "-", "Missed": "-", "False Alarms": "-", "Precision": "-", "Recall": "-"},
        ]
        df = pd.DataFrame(placeholder_data)
        st.dataframe(df, use_container_width=True)

with tab3:
    st.header("Analysis Details")
    
    st.subheader("Privacy Risk Analysis")
    st.write("""
    **Problem:** When an AI agent sends screenshots to a server for processing, it transmits all visible personal information on the screen—including names, phone numbers, emails, and financial details—to third-party infrastructure.
    
    **Legal Implications:** This creates a data privacy violation under the Digital Personal Data Protection Act, 2023, as sensitive personal data leaves the user's device without consent or control.
    
    **Security Risks:** Server-side processing means the AI provider or server operator can store, analyze, or sell this data, violating user trust and potentially leading to identity theft, fraud, or other harms.
    """)
    
    st.subheader("Sensitive Data Types")
    st.write("""
    The following kinds of data should never leave the device:
    - Names (full names, first/last names)
    - Phone numbers (mobile, landline)
    - Email addresses
    - Government IDs (Aadhaar numbers, PAN cards, passports, driver's licenses)
    - Financial information (bank account numbers, credit/debit card numbers, CVV, expiry dates)
    - Addresses (home address, permanent address, current address)
    - Dates of birth
    - Signatures
    - Photographs (especially in ID documents)
    - Passwords and PINs
    - Medical information (health records, prescriptions)
    - Employment details (employee ID, salary information)
    """)
    
    st.subheader("Technical Implementation")
    st.write("""
    **Stack:**
    - Tesseract OCR for text extraction from images
    - Presidio Analyzer with spaCy NER for entity detection
    - Custom recognizers for Indian-specific identifiers (Aadhaar, PAN)
    - PIL/Pillow for image processing
    
    **Workflow:**
    1. Capture screenshot of web page
    2. Extract text using Tesseract OCR
    3. Identify PII entities using spaCy NER
    4. Redact detected PII with black rectangles
    5. Send sanitized image to AI agent
    """)

# Footer
st.sidebar.markdown("---")
st.sidebar.write("**SIH 2026 Problem Statement 26171**")
st.sidebar.write("On-device Visual Perception for Light-weight Browser Agents")
st.sidebar.write("Proposed by: ISRO")
