#!/usr/bin/env python3
# Nobab AI defense for phishing
# Generated 2026-12-07 10:50:59.701648

import re
import urllib.request

def is_phishing_url(url):
    """
    Check if a URL is a phishing website by comparing it to a list of known phishing websites.
    """
    known_phishing_sites = ["https://www.phishingsite.com/", "https://phishingsite.org/"]
    for site in known_phishing_sites:
        if site in url:
            return True
    return False

def is_phishing_email(email):
    """
    Check if an email is a phishing email by comparing it to a list of known phishing emails.
    """
    known_phishing_emails = ["phishing@example.com", "phishing@example.org"]
    for email in known_phishing_emails:
        if email in email:
            return True
    return False

def main():
    """
    Main function to detect and mitigate phishing attacks.
    """
    # Get the user's input
    user_input = input("Enter the URL or email address: ")

    # Check if the input is a URL
    if re.match(r"^https?://", user_input):
        if is_phishing_url(user_input):
            print("This is a phishing website!")
        else:
            print("This is not a phishing website.")

    # Check if the input is an email
    elif re.match(r"^[^@]+@[^@]+\.[^@]+$", user_input):
        if is_phishing_email(user_input):
            print("This is a phishing email!")
        else:
            print("This is not a phishing email.")

    # Invalid input
    else:
        print("Invalid input!")

if __name__ == "__main__":
    main()