# Hash Explorer & Password Safety Toolkit (Educational) 🎓
  
## Project Overview
**Hash Explorer** is an **educational Python toolkit** for learning about password hashing, verification, password strength analysis, and safe variant generation.  
This tool demonstrates **defensive cybersecurity techniques** in a controlled environment.

- Identify common hash algorithms (MD5, SHA1, SHA256).  
- Generate hashes from plaintext.  
- Verify if a plaintext matches a hash.  
- Check password strength.  
- Generate password variants for educational purposes.

---

## Features
- **Hash Identification** – Detect hash type automatically.  
- **Hash Generation** – Create hashes for learning purposes.  
- **Verification** – Compare plaintext with hash.  
- **Password Strength Checker** – Rate passwords based on length, symbols, numbers, and letters.  
- **Variant Generator** – Create word variants (capitalization, substitutions, suffixes).

---

## Installation

```
# Clone the repository
git clone https://github.com/<your-username>/hash_explorer.git
cd hash_explorer
```
# Create virtual environment
```
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate  # Linux/Mac
```
# Install dependencies
```
pip install -r requirements.txt
```
---

## Usage
### 1️⃣ Identify a hash
```
python cracker_safe.py identify 5d41402abc4b2a76b9719d911017c592
# Output: md5
```
## 2️⃣ Generate a hash
```
python cracker_safe.py hash "hello" --algo sha256
```

## 3️⃣ Verify a plaintext against a hash
```
python cracker_safe.py verify hello 2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824 --algo sha256
# Output: Match
```

## 4️⃣ Check password strength
```
python cracker_safe.py strength "My$ecureP@ssw0rd"
# Output: Very Strong
```

## 5️⃣ Generate password variants
```
python cracker_safe.py variants password
# Output example:
# Password
# P@ssword
# Password123
# P@ssword2024
```
---

### Demo

1.Open terminal in project folder

2.Activate virtual environment

3.Run the commands above to demonstrate:

Hash identification

Hash generation

Verification

Password strength

Variant generation

Recommended: Record demo using OBS Studio or Windows Game Bar. Keep it under 1 minute.

---

### Folder Structure
```
hash_explorer/
├─ cracker_safe.py         # Main CLI tool
├─ hash_utils.py           # Hashing & identification functions
├─ rules.py                # Password variant generation
├─ strength.py             # Password strength checker
├─ tests/                  # Test files
│  ├─ __init__.py
│  ├─ test_hash_utils.py
│  └─ test_rules.py
├─ README.md
└─ requirements.txt
```
----

### Ethical Disclaimer

This project is strictly for educational purposes only.
Do not use it to crack passwords on systems you do not own. Always test in a safe, isolated environment.

---

### Future Improvements

GUI interface for beginners

Add more hash algorithms (bcrypt, Argon2)

More advanced password variant rules for training

---

### Author

Ninitha P - Final Year BCA Cybersecurity Student

---
