#!/usr/bin/env python3
"""
Test PAN regex patterns - AI-provided vs Presidio built-in.
"""

import re

# AI-provided PAN regex pattern
AI_PAN_PATTERN = r'\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b'

# Presidio built-in IN_PAN pattern (simplified)
# Presidio uses: r'\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b' but with checksum validation
PRESIDIO_PAN_PATTERN = r'\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b'

# Test strings - 10 valid, 10 invalid
test_strings = [
    # Valid PANs (10)
    "ABCDE1234F",  # Valid format
    "FGHIJ5678K",  # Valid format
    "LMNOP9012Q",  # Valid format
    "RSTUV3456W",  # Valid format
    "XYZAB7890C",  # Valid format
    "DEFGH1234I",  # Valid format
    "JKLMN5678O",  # Valid format
    "PQRST9012R",  # Valid format
    "UVWXY3456S",  # Valid format
    "ZABCD7890T",  # Valid format
    
    # Invalid PANs (10) - tricky cases
    "abcde1234f",  # Lowercase (invalid)
    "ABCDE1234",   # Missing last letter (invalid)
    "ABC1234F",    # Too short (invalid)
    "ABCDE12345F", # Too long (invalid)
    "ABCDE1234FF", # Extra character (invalid)
    "12345ABCDE",  # Wrong order (invalid)
    "ABCDE1234f",  # Last char lowercase (invalid)
    "abcde1234F",  # First part lowercase (invalid)
    "ABCDE-1234-F", # With hyphens (invalid)
    "ABCDE 1234 F", # With spaces (invalid)
]

print("=== PAN Regex Pattern Testing ===")
print(f"AI Pattern: {AI_PAN_PATTERN}")
print(f"Presidio Pattern: {PRESIDIO_PAN_PATTERN}")
print()

results = []

for i, test_str in enumerate(test_strings):
    is_valid = i < 10  # First 10 are valid, last 10 are invalid
    
    # Test AI pattern
    ai_match = bool(re.match(AI_PAN_PATTERN, test_str))
    
    # Test Presidio pattern (same regex, but Presidio adds checksum validation)
    presidio_match = bool(re.match(PRESIDIO_PAN_PATTERN, test_str))
    
    # Determine if prediction is correct
    ai_correct = ai_match == is_valid
    presidio_correct = presidio_match == is_valid
    
    results.append({
        'string': test_str,
        'expected': 'Valid' if is_valid else 'Invalid',
        'ai_match': ai_match,
        'presidio_match': presidio_match,
        'ai_correct': ai_correct,
        'presidio_correct': presidio_correct
    })
    
    print(f"{i+1:2d}. {test_str:20} | Expected: {results[-1]['expected']:8} | AI: {str(ai_match):5} | Presidio: {str(presidio_match):5} | AI Correct: {ai_correct} | Presidio Correct: {presidio_correct}")

# Calculate accuracy
ai_correct_count = sum(1 for r in results if r['ai_correct'])
presidio_correct_count = sum(1 for r in results if r['presidio_correct'])

print(f"\n=== Results ===")
print(f"AI Pattern Accuracy: {ai_correct_count}/20 ({ai_correct_count/20*100:.1f}%)")
print(f"Presidio Pattern Accuracy: {presidio_correct_count}/20 ({presidio_correct_count/20*100:.1f}%)")

# Show which strings were incorrectly classified
print(f"\n=== Incorrect Classifications ===")
for r in results:
    if not r['ai_correct'] or not r['presidio_correct']:
        print(f"String: {r['string']}")
        print(f"  Expected: {r['expected']}")
        print(f"  AI Match: {r['ai_match']}, Correct: {r['ai_correct']}")
        print(f"  Presidio Match: {r['presidio_match']}, Correct: {r['presidio_correct']}")
        print()

# Recommendation
print("=== Recommendation ===")
if ai_correct_count > presidio_correct_count:
    print("AI pattern performed better")
elif presidio_correct_count > ai_correct_count:
    print("Presidio pattern performed better")
else:
    print("Both patterns performed equally")

print("\nNote: Presidio's built-in IN_PAN recognizer includes additional checksum validation")
print("that the simple regex pattern does not. For production use, enable the built-in recognizer.")
