#!/usr/bin/env python3
# Nobab AI defense for phishing
# Generated 2026-12-18 00:07:45.181253

import re
import requests

def detect_phishing(url):
    # Check if the URL is valid
    if not url.startswith("http"):
        return False

    # Send a HEAD request to the URL to get the headers
    response = requests.head(url)
    if response.status_code != 200:
        return False

    # Check if the "Server" header is set
    if "Server" not in response.headers:
        return False

    # Check if the "Server" header is set to a known phishing server
    server_header = response.headers["Server"]
    if server_header == "Microsoft-IIS/10.0":
        return True

    return False

def mitigate_phishing(url):
    # Check if the URL is valid
    if not url.startswith("http"):
        return False

    # Send a GET request to the URL to get the HTML
    response = requests.get(url)
    if response.status_code != 200:
        return False

    # Check if the HTML contains a phishing pattern
    if re.search(r"http://\w+.phishing.com", response.text):
        return True

    return False

def main():
    # Get the URL from the user
    url = input("Enter the URL: ")

    # Detect and mitigate phishing attacks
    is_phishing = detect_phishing(url)
    if is_phishing:
        mitigate_phishing(url)

    # Print the result
    print("Is the URL a phishing attack?", is_phishing)

if __name__ == "__main__":
    main()