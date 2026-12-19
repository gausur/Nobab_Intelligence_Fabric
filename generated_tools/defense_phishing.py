#!/usr/bin/env python3
# Nobab AI defense for phishing
# Generated 2026-12-19 07:19:32.185196

import re
import requests

def detect_phishing(url):
    if not re.match(r"https?://", url):
        return False

    try:
        response = requests.get(url, timeout=5)
    except requests.exceptions.ConnectionError:
        return False

    if response.status_code != 200:
        return False

    if "phishing" in response.text.lower():
        return True

    return False

def mitigate_phishing(url):
    if detect_phishing(url):
        print("Phishing attack detected!")
    else:
        print("No phishing attack detected.")

url = "https://www.example.com"
mitigate_phishing(url)