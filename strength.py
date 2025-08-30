# strength.py
import re

COMMON_PW = {'password','123456','qwerty','letmein','admin','welcome'}

def password_strength(pw: str) -> dict:
    score = 0
    length = len(pw)
    if length >= 12:
        score += 3
    elif length >= 8:
        score += 2
    elif length >= 5:
        score += 1
    # character classes
    score += bool(re.search(r'[a-z]', pw))
    score += bool(re.search(r'[A-Z]', pw))
    score += bool(re.search(r'\d', pw))
    score += bool(re.search(r'[^A-Za-z0-9]', pw))
    # penalty for common pw
    if pw.lower() in COMMON_PW:
        score = 0
    # map to label
    if score >= 6:
        label = 'Very Strong'
    elif score >= 4:
        label = 'Strong'
    elif score >= 2:
        label = 'Weak'
    else:
        label = 'Very Weak'
    return {'score': score, 'label': label, 'length': length}
