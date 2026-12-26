#!/usr/bin/env python3
# Nobab AI defense for phishing
# Generated 2026-12-26 02:03:25.807948

import re
import smtplib

def detect_phishing_attacks(email):
    # Check if the email is from a legitimate domain
    if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email['From']):
        return True
    
    # Check if the email contains a suspicious link
    if re.search(r'(?i)(\b(https?|ftp):\/\/[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b)', email['Text']):
        return True
    
    # Check if the email contains a suspicious attachment
    if re.search(r'(?i)\.(exe|zip|rar|tar|gz|tgz|arj|cab|uue|jar|js)$', email['Attachments']):
        return True
    
    return False

def mitigate_phishing_attacks(email):
    # Move the email to a spam folder
    smtplib.SMTP('smtp.gmail.com', 587).sendmail(email['From'], email['To'], 'This is a phishing email. Move it to spam folder')

def main():
    # Read the email from the stdin
    email = input()
    
    # Detect and mitigate phishing attacks
    if detect_phishing_attacks(email):
        mitigate_phishing_attacks(email)

if __name__ == '__main__':
    main()