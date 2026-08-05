import hashlib
import time
from datetime import datetime


def hash_ciphertext(ciphertext):
    """
    Create a SHA-256 hash of ciphertext for vote verification receipts.
    """
    h = hashlib.sha256(str(ciphertext).encode()).hexdigest()
    return h[:16] 


