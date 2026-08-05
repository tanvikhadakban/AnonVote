import json
import os
from datetime import datetime

DATA_FOLDER = "data"
VOTE_FILE = os.path.join(DATA_FOLDER, "votes.json")
LOG_FILE = os.path.join(DATA_FOLDER, "logs.txt")


def init_storage():
    os.makedirs(DATA_FOLDER, exist_ok=True)

    if not os.path.exists(VOTE_FILE):
        with open(VOTE_FILE, "w") as f:
            json.dump([], f)

    if not os.path.exists(LOG_FILE):
        open(LOG_FILE, "a").close()


def save_vote(ciphertext):
    """Store encrypted vote + timestamp."""
    init_storage()

    with open(VOTE_FILE, "r") as f:
        votes = json.load(f)

    entry = {
        "ciphertext": str(ciphertext),  # keep as string (prevents overflow)
        "timestamp": datetime.now().isoformat()
    }

    votes.append(entry)

    with open(VOTE_FILE, "w") as f:
        json.dump(votes, f, indent=2)

    append_log(f"Saved encrypted vote: {entry['ciphertext'][:40]}...")


def load_votes():
    """Return list of ciphertext integers."""
    init_storage()

    with open(VOTE_FILE, "r") as f:
        votes = json.load(f)

    return [int(v["ciphertext"]) for v in votes]


def load_votes_full():
    """Full entries (ciphertext + timestamp)."""
    init_storage()
    with open(VOTE_FILE, "r") as f:
        return json.load(f)


def clear_votes():
    init_storage()
    with open(VOTE_FILE, "w") as f:
        json.dump([], f)
    append_log("All votes cleared.")


def append_log(message):
    """Write log entry using UTF-8 so emojis do not crash Windows."""
    init_storage()
    with open(LOG_FILE, "a", encoding="utf-8", errors="ignore") as f:
        f.write(f"[{datetime.now().isoformat()}] {message}\n")



def read_logs():
    """Return entire log file as string."""
    init_storage()
    with open(LOG_FILE, "r") as f:
        return f.read()
