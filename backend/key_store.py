import json
import os
from backend.paillier_full import generate_keys

KEY_FILE = "backend/keys.json"

def load_keys():
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "r") as f:
            data = json.load(f)
            pub = tuple(data["pub"])
            priv = tuple(data["priv"])
            return pub, priv
    else:
        pub, priv = generate_keys()
        save_keys(pub, priv)
        return pub, priv

def save_keys(pub, priv):
    with open(KEY_FILE, "w") as f:
        json.dump({
            "pub": list(pub),
            "priv": list(priv)
        }, f)
