import re

PHISHING_KW = [
    "email", "credential", "login", "password", "otp", "spoof", "phish", "link"
]

RANSOMWARE_KW = [
    "ransom", "encrypt", "bitcoin", "decrypt", "locker", "payment"
]

MALWARE_KW = [
    "trojan", "backdoor", "malware", "virus",'shellcode',
    "buffer overflow", "remote code execution", "rce"
]


def auto_label(text: str) -> str:
    text = text.lower()

    if any(k in text for k in PHISHING_KW):
        return "phishing"

    if any(k in text for k in RANSOMWARE_KW):
        return "ransomware"

    if any(k in text for k in MALWARE_KW):
        return "malware"

    return "other"