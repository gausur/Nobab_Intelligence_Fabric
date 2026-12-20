#!/usr/bin/env python3
# Nobab AI defense for phishing
# Generated 2026-12-20 15:06:54.972525

import re
import urllib.parse
from urllib.parse import urlparse

def is_phishing_attempt(url):
    parsed_url = urlparse(url)
    if not parsed_url.scheme or not parsed_url.netloc:
        return True
    if re.match(r'[a-zA-Z0-9]+\.[a-zA-Z0-9]+\.[a-zA-Z0-9]+', parsed_url.netloc):
        return True
    if re.match(r'[a-zA-Z0-9]+\.[a-zA-Z0-9]+\.[a-zA-Z0-9]+\.[a-zA-Z0-9]+', parsed_url.netloc):
        return True
    return False

def mitigate_phishing_attempt(url):
    if is_phishing_attempt(url):
        raise ValueError('Phishing attempt detected')

mitigate_phishing_attempt('http://www.example.com')