# hash_utils.py
import re
import hashlib

def identify_hash(h: str) -> str:
    """Return a probable hash algorithm or 'unknown'."""
    h = h.strip()
    # bcrypt / scrypt style prefixes
    if re.fullmatch(r'\$2[aby]\$.{56}', h):
        return 'bcrypt'
    if re.fullmatch(r'\$argon2id\$.*', h):
        return 'argon2id'
    # hex-only detection for common lengths
    if not re.fullmatch(r'[0-9a-fA-F]+', h):
        return 'not-hex'
    length = len(h)
    mapping = {32: 'md5', 40: 'sha1', 56: 'sha224', 64: 'sha256', 96: 'sha384', 128: 'sha512'}
    return mapping.get(length, 'unknown')

def hash_text(text: str, algo: str = 'sha256') -> str:
    """Return hex digest of text using algo (common hashlib algorithms)."""
    algo = algo.lower()
    # Only allow safe hashing algorithms from hashlib (no PBKDF2 here)
    if algo not in hashlib.algorithms_available and algo not in hashlib.algorithms_guaranteed:
        raise ValueError(f"Algorithm {algo} not available on this system.")
    h = hashlib.new(algo)
    h.update(text.encode('utf-8'))
    return h.hexdigest()

def verify_plaintext_matches_hash(plaintext: str, target_hash: str, algo: str = None) -> bool:
    """
    Verify whether plaintext hashes to target_hash.
    If algo is None, try to guess algorithm from hash length and use that.
    """
    if algo is None:
        algo = identify_hash(target_hash)
        if algo in ('unknown', 'not-hex'):
            raise ValueError("Could not identify hash algorithm — please supply --algo.")
    if algo in ('bcrypt', 'argon2id'):
        raise ValueError("This simple verifier does not support bcrypt/argon2id. Use dedicated libs.")
    computed = hash_text(plaintext, algo)
    return computed.lower() == target_hash.lower()
