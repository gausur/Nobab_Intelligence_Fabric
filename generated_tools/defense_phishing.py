#!/usr/bin/env python3
# Nobab AI defense for phishing
# Generated 2026-12-16 13:04:51.255395

import re
import smtplib

def check_email_for_phishing(email):
    # Check if the email is valid
    if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
        return False

    # Check if the email is from a trusted sender
    if not email.startswith('trusted-sender@example.com'):
        return False

    # Check if the email contains any suspicious links
    if re.search(r'https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}/', email):
        return False

    # Check if the email contains any suspicious attachment
    if re.search(r'Content-Disposition: attachment', email):
        return False

    # Check if the email contains any suspicious content
    if re.search(r'X-Mailer: ', email):
        return False

    # Check if the email contains any suspicious headers
    if re.search(r'X-', email):
        return False

    return True

def mitigate_phishing_attack(email):
    # Send the email to the spam folder
    smtplib.sendmail('spam@example.com', email)

    # Send a notification to the user
    print(f'The email {email} was detected as a phishing attack and was sent to the spam folder.')

def main():
    # Read the email from the input
    email = input('Enter the email to check: ')

    # Check if the email is valid and from a trusted sender
    if check_email_for_phishing(email):
        mitigate_phishing_attack(email)
    else:
        print(f'The email {email} is not valid or is not from a trusted sender.')

if __name__ == '__main__':
    main()