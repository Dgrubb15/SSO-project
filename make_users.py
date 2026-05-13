import os
import json
import hashlib

def hash_password(password, salt):
    return hashlib.sha256((password + salt).encode()).hexdigest()

users = {
    "admin": {
        "salt": "abc123",
        "password_hash": hash_password("admin123", "abc123"),
        "role": "admin"
    },
    "auditor": {
        "salt": "xyz789",
        "password_hash": hash_password("audit123", "xyz789"),
        "role": "auditor"
    }
}

# get current folder safely
file_path = os.path.join(os.path.dirname(__file__), "users.json")

with open(file_path, "w") as f:
    json.dump(users, f, indent=4)

print("users.json created successfully")