#!/usr/bin/env python3
# Nobab AI defense for phishing
# Generated 2026-12-11 21:53:09.225678

import re
import smtplib

def detect_phishing_attacks(email):
    pattern = r"(https?://\S+)"
    url_match = re.search(pattern, email.body)
    if url_match:
        url = url_match.group(1)
        if not url.startswith("https://www.example.com/"):
            return True
    return False

def mitigate_phishing_attacks(email):
    sender_domain = email.sender.split("@")[1]
    if sender_domain != "example.com":
        return True
    return False

def main():
    email = input("Enter email: ")
    if detect_phishing_attacks(email):
        print("Phishing attack detected!")
    else:
        print("No phishing attack detected.")

if __name__ == "__main__":
    main()