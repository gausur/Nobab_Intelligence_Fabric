#!/usr/bin/env python3
# Nobab AI defense for phishing
# Generated 2026-12-20 19:12:09.511431

import re
import urllib.parse

def is_phishing_attack(url):
    parsed_url = urllib.parse.urlparse(url)
    if parsed_url.scheme != "https":
        return True
    if parsed_url.netloc.endswith(".com"):
        return True
    return False

def mitigate_phishing_attack(url):
    parsed_url = urllib.parse.urlparse(url)
    if parsed_url.scheme != "https":
        return f"https://{parsed_url.netloc}{parsed_url.path}"
    else:
        return url

def main():
    url = input("Enter a URL: ")
    if is_phishing_attack(url):
        print("Phishing attack detected!")
        mitigated_url = mitigate_phishing_attack(url)
        print(f"Mitigated URL: {mitigated_url}")
    else:
        print("No phishing attack detected.")

if __name__ == "__main__":
    main()