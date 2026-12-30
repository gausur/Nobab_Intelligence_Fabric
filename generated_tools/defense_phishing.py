#!/usr/bin/env python3
# Nobab AI defense for phishing
# Generated 2026-12-30 22:38:50.248133

import re
import smtplib

def check_for_phishing(email):
    # Check if the email contains any suspicious links
    if re.search(r"http[s]?://[a-zA-Z0-9./]", email):
        return True

    # Check if the email is trying to trick the user
    if re.search(r"(?i)((click|visit|view) ?(?:this)? ?(?:link|site|page|button)|(?:please|kindly) ?click on the link below)", email):
        return True

    # Check if the email is trying to use a similar domain as the recipient
    if re.search(r"[a-zA-Z0-9.]+\.(?:com|org|edu|gov)", email):
        return True

    return False

def send_email(email):
    # Send an email to the user to inform them of the phishing attempt
    message = f"Subject: Phishing attempt detected on your account\n\nWe have detected a phishing attempt on your account.\n\nThis is an automated message, please do not reply to it.\n\nSincerely,\n{email}"
    smtplib.sendmail("noreply@example.com", email, message)

def main():
    # Check if the email is a phishing attempt
    email = "user@example.com"
    if check_for_phishing(email):
        send_email(email)
        return

    # If the email is not a phishing attempt, send it normally
    smtplib.sendmail("sender@example.com", email, "This is a normal email")

if __name__ == "__main__":
    main()