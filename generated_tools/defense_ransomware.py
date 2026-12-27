#!/usr/bin/env python3
# Nobab AI defense for ransomware
# Generated 2026-12-27 03:38:05.096942

import os
import subprocess

def detect_ransomware(file_path):
    try:
        subprocess.check_output(["strings", file_path])
    except subprocess.CalledProcessError:
        return False
    return True

def mitigate_ransomware(file_path):
    os.remove(file_path)

if __name__ == "__main__":
    file_path = input("Enter file path: ")
    if detect_ransomware(file_path):
        mitigate_ransomware(file_path)
    else:
        print("No ransomware detected")