#!/usr/bin/env python3
# Nobab AI defense for ransomware
# Generated 2026-12-26 08:01:51.259254

import os
import re

def detect_ransomware(file_path):
    with open(file_path, "r") as f:
        contents = f.read()
        if re.search(r"(ransomware|encrypted|demand)", contents, re.I):
            return True
    return False

def mitigate_ransomware(file_path):
    if detect_ransomware(file_path):
        os.remove(file_path)
        print("Ransomware detected and mitigated.")
    else:
        print("No ransomware detected.")

def main():
    file_path = "example.txt"
    mitigate_ransomware(file_path)

if __name__ == "__main__":
    main()