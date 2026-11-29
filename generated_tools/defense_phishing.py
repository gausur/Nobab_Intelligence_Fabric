#!/usr/bin/env python3
# Nobab AI defense for phishing
# Generated 2026-11-29 17:24:30.298788

import re
import requests
import urllib.parse

def detect_phishing(url):
    parsed_url = urllib.parse.urlparse(url)
    if parsed_url.scheme != "https":
        return "Invalid URL"
    try:
        response = requests.get(url)
        if response.status_code != 200:
            return "Invalid URL"
        if "phish" in response.text.lower():
            return "Possible phishing attempt"
        else:
            return "No phishing detected"
    except requests.exceptions.ConnectionError:
        return "Invalid URL"

def mitigate_phishing(url):
    parsed_url = urllib.parse.urlparse(url)
    if parsed_url.scheme != "https":
        return "Invalid URL"
    try:
        response = requests.get(url)
        if response.status_code != 200:
            return "Invalid URL"
        if "phish" in response.text.lower():
            return "Possible phishing attempt"
        else:
            return "No phishing detected"
    except requests.exceptions.ConnectionError:
        return "Invalid URL"