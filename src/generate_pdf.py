#!/usr/bin/env python3
"""
Generate PDF report from markdown content.
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY

# Read the markdown content
with open('notes/final_report.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Create PDF
pdf_path = 'notes/final_report.pdf'
doc = SimpleDocTemplate(pdf_path, pagesize=letter,
                       rightMargin=72, leftMargin=72,
                       topMargin=72, bottomMargin=18)

# Styles
styles = getSampleStyleSheet()
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=24,
    textColor=colors.HexColor('#1a365d'),
    spaceAfter=30,
    alignment=TA_CENTER
)

heading_style = ParagraphStyle(
    'CustomHeading',
    parent=styles['Heading2'],
    fontSize=16,
    textColor=colors.HexColor('#2c5282'),
    spaceAfter=12,
    spaceBefore=20
)

body_style = ParagraphStyle(
    'CustomBody',
    parent=styles['BodyText'],
    fontSize=11,
    leading=14,
    alignment=TA_JUSTIFY,
    spaceAfter=12
)

# Build PDF content
elements = []

# Title
elements.append(Paragraph("SIH 2026 Problem Statement 26171", title_style))
elements.append(Paragraph("Presidio Image Redactor", title_style))
elements.append(Spacer(1, 20))

# Process content line by line
lines = content.split('\n')
current_section = ""

for line in lines:
    line = line.strip()
    
    if line.startswith('# '):
        # Main title
        elements.append(Paragraph(line[2:], title_style))
        elements.append(Spacer(1, 10))
    elif line.startswith('## '):
        # Section heading
        elements.append(Paragraph(line[3:], heading_style))
        elements.append(Spacer(1, 5))
    elif line.startswith('### '):
        # Subsection heading
        elements.append(Paragraph(line[4:], heading_style))
        elements.append(Spacer(1, 3))
    elif line.startswith('- '):
        # List item
        elements.append(Paragraph("• " + line[2:], body_style))
    elif line.startswith('|'):
        # Table row - skip for now
        continue
    elif line and not line.startswith('```') and not line.startswith('!'):
        # Regular text
        if line:
            elements.append(Paragraph(line, body_style))
            elements.append(Spacer(1, 5))
    elif line.startswith('```'):
        # Code block - skip for now
        continue

# Add page numbers
from reportlab.platypus import PageBreak

def add_page_numbers(canvas, doc):
    page_num = canvas.getPageNumber()
    text = f"Page {page_num}"
    canvas.saveState()
    canvas.setFont('Helvetica', 9)
    canvas.drawRightString(7.5*inch, 0.5*inch, text)
    canvas.restoreState()

# Build PDF
doc.build(elements, onFirstPage=add_page_numbers, onLaterPages=add_page_numbers)

print(f"PDF generated successfully: {pdf_path}")
