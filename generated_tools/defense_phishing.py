#!/usr/bin/env python3
# Nobab AI defense for phishing
# Generated 2027-01-01 09:08:31.599036

import re

def is_phishing_attack(url):
    pattern = r"^https?:\/\/[^\.]+\.(?:com|net|org)\/.*"
    if re.match(pattern, url):
        return False
    else:
        return True

def mitigate_phishing_attack(url):
    if is_phishing_attack(url):
        print("Phishing attack detected!")
        return None
    else:
        return url

if __name__ == "__main__":
    url = input("Enter the URL: ")
    mitigate_phishing_attack(url)