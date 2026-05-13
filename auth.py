import hashlib
import json



def hash_password(password, salt):
    return hashlib.sha256((password + salt).encode()).hexdigest()



def load_users():
    with open("security/users.json", "r") as file:
        return json.load(file)



def login():
    users = load_users()

    print("\n=== Secure System Observer Login ===")
    username = input("Username: ")
    password = input("Password: ")

    # check if user exists
    if username not in users:
        print("Login failed: user not found")
        return None

    user_data = users[username]

    salt = user_data["salt"]
    stored_hash = user_data["password_hash"]

    # hash input password
    entered_hash = hash_password(password, salt)

    # compare hashes
    if entered_hash == stored_hash:
        print("Login successful")
        print("Role:", user_data["role"])
        return user_data["role"]
    else:
        print("Login failed: incorrect password")
        return None