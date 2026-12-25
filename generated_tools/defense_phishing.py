#!/usr/bin/env python3
# Nobab AI defense for phishing
# Generated 2026-12-25 21:48:58.037493

import re
import requests

def detect_phishing_attack(url):
    # Check if the URL is valid
    if not re.match(r'^https?://', url):
        return False

    # Send a request to the URL to check if it's a phishing site
    try:
        response = requests.get(url, timeout=5)
    except requests.exceptions.ConnectionError:
        return False

    # Check if the response is valid
    if response.status_code != 200:
        return False

    # Check if the response contains any suspicious patterns
    if re.search(r'phish|fishing|scam', response.text, re.I):
        return True

    # If none of the above patterns are found, return False
    return False

# Example usage
url = 'https://www.example.com'
if detect_phishing_attack(url):
    print('Phishing attack detected!')
else:
    print('No phishing attack detected.')