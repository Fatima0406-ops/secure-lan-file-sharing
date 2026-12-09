from cryptography.fernet import Fernet
from .config import FERNET_KEY

_f = Fernet(FERNET_KEY.encode())

def encrypt_text(t: str) -> str:
    return _f.encrypt(t.encode()).decode()

def decrypt_text(t: str) -> str:
    return _f.decrypt(t.encode()).decode()
