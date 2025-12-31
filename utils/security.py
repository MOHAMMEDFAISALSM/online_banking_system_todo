import hashlib
import os

def hash_password(password: str) -> str:
    """Hash a password using PBKDF2 with SHA256 and a random salt."""
    salt = os.urandom(32)
    # 100,000 iterations
    pwd_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    # storage format: salt:hash
    return salt.hex() + ':' + pwd_hash.hex()

def verify_password(stored_password: str, provided_password: str) -> bool:
    """Verify a stored password against a provided password."""
    try:
        salt_hex, pwd_hash_hex = stored_password.split(':')
        salt = bytes.fromhex(salt_hex)
        new_hash = hashlib.pbkdf2_hmac('sha256', provided_password.encode('utf-8'), salt, 100000)
        return new_hash.hex() == pwd_hash_hex
    except Exception:
        return False
