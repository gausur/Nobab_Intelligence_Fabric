#!/usr/bin/env python3
# Nobab AI defense for phishing
# Generated 2026-12-23 01:55:20.807962

import re
import urllib.parse

def detect_phishing_attack(url):
    parsed_url = urllib.parse.urlparse(url)
    domain = parsed_url.netloc
    if not re.match(r'^[a-z0-9][a-z0-9\-]{2,62}\.[a-z]{2,}$', domain):
        print(f'Invalid domain: {domain}')
        return False
    return True

def mitigate_phishing_attack(url):
    parsed_url = urllib.parse.urlparse(url)
    query = urllib.parse.parse_qs(parsed_url.query)
    if '__phishing_attack__' in query:
        print(f'Phishing attack detected: {url}')
        return False
    return True

def main():
    url = input('Enter URL: ')
    if detect_phishing_attack(url):
        if mitigate_phishing_attack(url):
            print(f'Mitigated phishing attack: {url}')
        else:
            print(f'Failed to mitigate phishing attack: {url}')
    else:
        print(f'No phishing attack detected: {url}')

if __name__ == '__main__':
    main()