#!/usr/bin/env python3
# Nobab AI defense for phishing
# Generated 2027-01-02 11:54:45.873749

import re
import requests

def detect_phishing(url):
    """
    Detect phishing attacks by checking if the URL is a safe domain.
    """
    if re.match(r"https?://([a-z0-9.]*)\.example\.com$", url):
        return True
    else:
        return False

def mitigate_phishing(url):
    """
    Mitigate phishing attacks by redirecting to a safe domain.
    """
    if detect_phishing(url):
        return "https://example.com"
    else:
        return url

def main():
    """
    Main function to run the phishing detection and mitigation script.
    """
    url = input("Enter the URL: ")
    if detect_phishing(url):
        print("Phishing attack detected!")
        mitigated_url = mitigate_phishing(url)
        print("Redirecting to a safe domain:", mitigated_url)
    else:
        print("No phishing attack detected.")

if __name__ == "__main__":
    main()