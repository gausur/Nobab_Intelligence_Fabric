#!/usr/bin/env python3
# Nobab AI defense for phishing
# Generated 2026-12-21 01:54:37.388208

import re
import smtplib

def detect_phishing(email):
    # Check if the email is from a known phishing domain
    if email['from'].split('@')[1] in ['phishingdomain1.com', 'phishingdomain2.com']:
        return True
    # Check if the email contains a suspicious link
    if re.search(r'http[s]?://[^\s]+', email['text']):
        return True
    # Check if the email contains a suspicious attachment
    if re.search(r'attachment[^\s]+', email['text']):
        return True
    # Check if the email contains a suspicious file extension
    if re.search(r'[^\.]+\.[^\s]+', email['text']):
        return True
    # Check if the email contains a suspicious keyword
    if re.search(r'phishing[^\s]+', email['text']):
        return True
    return False

def mitigate_phishing(email):
    # Send a notification to the sender
    subject = f'Phishing attack detected in your email: {email["from"]}'
    body = f'The email you sent to {email["to"]} contained a phishing attack. Please be cautious when clicking on links or downloading attachments from unverified sources.'
    sender = 'phishing@detector.com'
    recipient = email["from"]
    smtplib.sendmail(sender, recipient, subject, body)

# Loop through the emails and detect and mitigate phishing attacks
for email in emails:
    if detect_phishing(email):
        mitigate_phishing(email)