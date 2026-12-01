# Privacy Risk Analysis

## Problem Statement 26171 Context

**SIH 2026 Problem Statement 26171:** On-device Visual Perception for Light-weight Browser Agents (ISRO)

This problem addresses the need for AI browser agents to understand web pages visually without sending sensitive user data to external servers.

## Privacy Risk: 3 Lines

1. When an AI agent sends screenshots to a server for processing, it transmits all visible personal information on the screen—including names, phone numbers, emails, and financial details—to third-party infrastructure.

2. This creates a data privacy violation under the Digital Personal Data Protection Act, 2023, as sensitive personal data leaves the user's device without consent or control, potentially exposing it to unauthorized access, breaches, or misuse.

3. Server-side processing also means the AI provider or server operator can store, analyze, or sell this data, violating user trust and potentially leading to identity theft, fraud, or other harms.

## Sensitive Data Types on Typical Forms

The following kinds of data should never leave the device:

- **Names** (full names, first/last names)
- **Phone numbers** (mobile, landline)
- **Email addresses**
- **Government IDs** (Aadhaar numbers, PAN cards, passports, driver's licenses)
- **Financial information** (bank account numbers, credit/debit card numbers, CVV, expiry dates)
- **Addresses** (home address, permanent address, current address)
- **Dates of birth**
- **Signatures**
- **Photographs** (especially in ID documents)
- **Passwords and PINs**
- **Medical information** (health records, prescriptions)
- **Employment details** (employee ID, salary information)
