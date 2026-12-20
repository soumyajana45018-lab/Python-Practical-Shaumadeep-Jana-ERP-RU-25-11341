# Name: Shaumadeep Jana
# Roll Number: ERP-RU-25-11341
# Unit: 1
# Question Number: 1.2

import re
from collections import Counter

def analyze_text(paragraph):
    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
    counts = {
        "Uppercase": sum(ch.isupper() for ch in paragraph),
        "Lowercase": sum(ch.islower() for ch in paragraph),
        "Digits": sum(ch.isdigit() for ch in paragraph),
        "Special symbols": sum(not ch.isalnum() and not ch.isspace() for ch in paragraph),
        "Spaces": sum(ch.isspace() for ch in paragraph)
    }

    palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    reversed_words = [w[::-1] for w in words]

    print("\n--- TEXT FORENSICS REPORT ---")
    print("Word count:", len(words))
    print("Sentence count:", len(sentences))
    print("Character breakdown:")
    for label, value in counts.items():
        print(f"  {label}: {value}")
    print("Palindrome words:", palindrome_words or "None")
    print("Reversed words:", reversed_words)

    # Mask an email address or phone number if one is present.
    masked = re.sub(r"([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+\.[A-Za-z]{2,})",
                    r"\1***\2", paragraph)
    masked = re.sub(r"\b(\d{2})\d{6}(\d{2})\b", r"\1******\2", masked)
    print("Masked preview:", masked)

def check_password(password):
    rules = [
        ("At least 10 characters", len(password) >= 10),
        ("Contains uppercase and lowercase", any(c.isupper() for c in password) and any(c.islower() for c in password)),
        ("Contains a digit", any(c.isdigit() for c in password)),
        ("Contains a special symbol", any(not c.isalnum() and not c.isspace() for c in password)),
        ("Contains no spaces", not any(c.isspace() for c in password))
    ]
    score = sum(passed for _, passed in rules)
    print("\n--- PASSWORD POLICY REPORT ---")
    for rule, passed in rules:
        print(f"{'[PASS]' if passed else '[FAIL]'} {rule}")
    print(f"Strength score: {score}/5")

def main():
    paragraph = input("Enter a multi-word paragraph: ")
    password = input("Enter a candidate password: ")
    analyze_text(paragraph)
    check_password(password)

if __name__ == "__main__":
    main()
