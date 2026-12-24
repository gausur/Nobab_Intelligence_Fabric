#!/usr/bin/env python3
# Nobab AI defense for phishing
# Generated 2026-12-24 09:45:39.786453

import re
import urllib.parse

def detect_phishing(url):
    # Check if the URL is a valid URL
    if not re.match(r'^https?://', url):
        return False

    # Parse the URL and extract the domain
    parsed_url = urllib.parse.urlparse(url)
    domain = parsed_url.netloc

    # Check if the domain is a valid domain
    if not re.match(r'^[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', domain):
        return False

    # Check if the domain is in the list of known phishing domains
    with open('phishing_domains.txt') as f:
        known_domains = f.read().splitlines()
    if domain in known_domains:
        return True

    # Check if the URL is in the list of known phishing URLs
    with open('phishing_urls.txt') as f:
        known_urls = f.read().splitlines()
    if url in known_urls:
        return True

    # If none of the above checks are true, the URL is not a phishing URL
    return False

def mitigate_phishing(url):
    # Check if the URL is a valid URL
    if not re.match(r'^https?://', url):
        return False

    # Parse the URL and extract the domain
    parsed_url = urllib.parse.urlparse(url)
    domain = parsed_url.netloc

    # Check if the domain is a valid domain
    if not re.match(r'^[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', domain):
        return False

    # Check if the domain is in the list of known phishing domains
    with open('phishing_domains.txt') as f:
        known_domains = f.read().splitlines()
    if domain in known_domains:
        return True

    # Check if the URL is in the list of known phishing URLs
    with open('phishing_urls.txt') as f:
        known_urls = f.read().splitlines()
    if url in known_urls:
        return True

    # If none of the above checks are true, the URL is not a phishing URL
    return False

# Example usage:
url = "http://www.example.com"
is_phishing = detect_phishing(url)
if is_phishing:
    print("Phishing attack detected!")
else:
    print("No phishing attack detected.")