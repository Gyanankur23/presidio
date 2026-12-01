#!/usr/bin/env python3
"""
Generate 12 fake form HTML files with various PII for testing Presidio Image Redactor.
"""

import os
import random

# Create output directory
output_dir = "screenshots"
os.makedirs(output_dir, exist_ok=True)

# Fake data generators
def generate_fake_data():
    """Generate random fake personal data."""
    first_names = ["Rahul", "Priya", "Amit", "Sneha", "Vikram", "Anjali", "Raj", "Kavya", "Arjun", "Meera"]
    last_names = ["Sharma", "Patel", "Singh", "Kumar", "Gupta", "Mehta", "Reddy", "Nair", "Joshi", "Verma"]
    cities = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune", "Ahmedabad"]
    states = ["Maharashtra", "Delhi", "Karnataka", "Tamil Nadu", "West Bengal", "Telangana", "Gujarat"]

    # Generate Aadhaar-style number (12 digits starting with 0 or 1)
    aadhaar = random.choice(["0", "1"]) + "".join([str(random.randint(0, 9)) for _ in range(11)])

    # Generate PAN-style number (5 letters, 4 digits, 1 letter)
    pan = "".join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ", k=5)) + "".join([str(random.randint(0, 9)) for _ in range(4)]) + random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

    # Generate phone number
    phone = "".join([str(random.randint(0, 9)) for _ in range(10)])

    # Generate email
    email = f"{random.choice(first_names).lower()}.{random.choice(last_names).lower()}@example.com"

    return {
        "first_name": random.choice(first_names),
        "last_name": random.choice(last_names),
        "full_name": f"{random.choice(first_names)} {random.choice(last_names)}",
        "phone": phone,
        "email": email,
        "aadhaar": aadhaar,
        "pan": pan,
        "address": f"{random.randint(1, 999)}, {random.choice(['MG Road', 'Park Street', 'Anna Salai', 'Link Road'])}, {random.choice(cities)}",
        "city": random.choice(cities),
        "state": random.choice(states),
        "pincode": "".join([str(random.randint(0, 9)) for _ in range(6)]),
        "dob": f"{random.randint(1, 28):02d}/{random.randint(1, 12):02d}/{random.randint(1980, 2000)}",
    }

# Form templates
form_templates = [
    # Form 1: Basic registration
    """
    <h1>User Registration Form</h1>
    <form>
        <label>Full Name:</label><br>
        <input type="text" value="{full_name}"><br><br>
        <label>Phone Number:</label><br>
        <input type="text" value="{phone}"><br><br>
        <label>Email:</label><br>
        <input type="email" value="{email}"><br><br>
        <label>Aadhaar Number:</label><br>
        <input type="text" value="{aadhaar}"><br><br>
        <label>PAN Card:</label><br>
        <input type="text" value="{pan}"><br><br>
        <label>Address:</label><br>
        <textarea>{address}</textarea><br><br>
        <label>City:</label><br>
        <input type="text" value="{city}"><br><br>
        <label>State:</label><br>
        <input type="text" value="{state}"><br><br>
        <label>Pincode:</label><br>
        <input type="text" value="{pincode}"><br><br>
        <label>Date of Birth:</label><br>
        <input type="text" value="{dob}"><br><br>
        <button type="submit">Submit</button>
    </form>
    """,
    # Form 2: Employee details
    """
    <h1>Employee Onboarding Form</h1>
    <h3>Personal Information</h3>
    <form>
        <label>Name:</label><br>
        <input type="text" value="{full_name}"><br><br>
        <label>Contact:</label><br>
        <input type="text" value="{phone}"><br><br>
        <label>Email ID:</label><br>
        <input type="email" value="{email}"><br><br>
        <h3>Identification</h3>
        <label>Aadhaar:</label><br>
        <input type="text" value="{aadhaar}"><br><br>
        <label>PAN:</label><br>
        <input type="text" value="{pan}"><br><br>
        <h3>Address Details</h3>
        <label>Current Address:</label><br>
        <textarea>{address}</textarea><br><br>
        <label>City:</label><br>
        <input type="text" value="{city}"><br><br>
        <label>State:</label><br>
        <input type="text" value="{state}"><br><br>
        <label>PIN Code:</label><br>
        <input type="text" value="{pincode}"><br><br>
        <label>Date of Birth:</label><br>
        <input type="text" value="{dob}"><br><br>
        <button type="submit">Complete Registration</button>
    </form>
    """,
    # Form 3: Banking form
    """
    <h1>Account Opening Form</h1>
    <form>
        <h2>Personal Details</h2>
        <label>Applicant Name:</label><br>
        <input type="text" value="{full_name}"><br><br>
        <label>Mobile Number:</label><br>
        <input type="text" value="{phone}"><br><br>
        <label>Email Address:</label><br>
        <input type="email" value="{email}"><br><br>
        <h2>KYC Information</h2>
        <label>Aadhaar Card Number:</label><br>
        <input type="text" value="{aadhaar}"><br><br>
        <label>PAN Card Number:</label><br>
        <input type="text" value="{pan}"><br><br>
        <h2>Residential Address</h2>
        <label>Address:</label><br>
        <textarea>{address}</textarea><br><br>
        <label>City:</label><br>
        <input type="text" value="{city}"><br><br>
        <label>State:</label><br>
        <input type="text" value="{state}"><br><br>
        <label>Pincode:</label><br>
        <input type="text" value="{pincode}"><br><br>
        <label>Date of Birth:</label><br>
        <input type="text" value="{dob}"><br><br>
        <button type="submit">Open Account</button>
    </form>
    """,
    # Form 4: Medical form
    """
    <h1>Patient Registration</h1>
    <form>
        <label>Patient Name:</label><br>
        <input type="text" value="{full_name}"><br><br>
        <label>Contact Number:</label><br>
        <input type="text" value="{phone}"><br><br>
        <label>Email:</label><br>
        <input type="email" value="{email}"><br><br>
        <label>Aadhaar Number:</label><br>
        <input type="text" value="{aadhaar}"><br><br>
        <label>PAN Card:</label><br>
        <input type="text" value="{pan}"><br><br>
        <label>Address:</label><br>
        <textarea>{address}</textarea><br><br>
        <label>City:</label><br>
        <input type="text" value="{city}"><br><br>
        <label>State:</label><br>
        <input type="text" value="{state}"><br><br>
        <label>Pincode:</label><br>
        <input type="text" value="{pincode}"><br><br>
        <label>Date of Birth:</label><br>
        <input type="text" value="{dob}"><br><br>
        <button type="submit">Register Patient</button>
    </form>
    """,
    # Form 5: Insurance form
    """
    <h1>Insurance Policy Application</h1>
    <form>
        <h2>Policyholder Information</h2>
        <label>Full Name:</label><br>
        <input type="text" value="{full_name}"><br><br>
        <label>Phone:</label><br>
        <input type="text" value="{phone}"><br><br>
        <label>Email:</label><br>
        <input type="email" value="{email}"><br><br>
        <h2>Identification Documents</h2>
        <label>Aadhaar Number:</label><br>
        <input type="text" value="{aadhaar}"><br><br>
        <label>PAN Card:</label><br>
        <input type="text" value="{pan}"><br><br>
        <h2>Address</h2>
        <label>Permanent Address:</label><br>
        <textarea>{address}</textarea><br><br>
        <label>City:</label><br>
        <input type="text" value="{city}"><br><br>
        <label>State:</label><br>
        <input type="text" value="{state}"><br><br>
        <label>Pincode:</label><br>
        <input type="text" value="{pincode}"><br><br>
        <label>Date of Birth:</label><br>
        <input type="text" value="{dob}"><br><br>
        <button type="submit">Apply for Policy</button>
    </form>
    """,
]

# Generate 12 forms (2-3 variations of each template)
forms_data = []
for i in range(12):
    template_idx = i % len(form_templates)
    data = generate_fake_data()
    form_html = form_templates[template_idx].format(**data)
    
    # Add some variation in styling
    variations = [
        "font-family: Arial, sans-serif; background-color: #f5f5f5;",
        "font-family: 'Times New Roman', serif; background-color: #fff;",
        "font-family: 'Courier New', monospace; background-color: #f0f0f0;",
        "font-family: Verdana, sans-serif; background-color: #fafafa;",
    ]
    
    variation = variations[i % len(variations)]
    
    html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{
            {variation}
            padding: 20px;
            max-width: 800px;
            margin: 0 auto;
        }}
        h1 {{ color: #333; border-bottom: 2px solid #007bff; padding-bottom: 10px; }}
        h2, h3 {{ color: #555; }}
        label {{ font-weight: bold; color: #333; }}
        input, textarea {{ width: 100%; padding: 8px; margin: 5px 0; border: 1px solid #ddd; border-radius: 4px; }}
        button {{ background-color: #007bff; color: white; padding: 12px 24px; border: none; border-radius: 4px; cursor: pointer; font-size: 16px; }}
        button:hover {{ background-color: #0056b3; }}
    </style>
</head>
<body>
{form_html}
</body>
</html>
"""
    
    filename = f"form_{i+1:02d}.html"
    filepath = os.path.join(output_dir, filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    forms_data.append({
        'filename': filename,
        'form_number': i+1,
        'template': template_idx + 1,
        **data
    })
    
    print(f"Generated {filename}")

# Save metadata for answer key
import json
with open(os.path.join(output_dir, 'answer_key.json'), 'w', encoding='utf-8') as f:
    json.dump(forms_data, f, indent=2)

print(f"\nGenerated {len(forms_data)} forms")
print(f"Answer key saved to {output_dir}/answer_key.json")
print("\nNext steps:")
print("1. Open each HTML file in a browser")
print("2. Take screenshots of each form")
print("3. Save screenshots as PNG files in the screenshots/ directory")
