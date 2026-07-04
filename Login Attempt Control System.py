#Login Attempt Control System
import hashlib
import time
import os

USER_FILE = "users.txt"
MAX_ATTEMPTS = 3
LOCK_TIME = 30

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def load_users():
    users = {}
    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r") as file:
            for line in file:
                username, password = line.strip().split("|")
                users[username] = password
    return users

def register():
    users = load_users()

    username = input("Create Username: ")

    if username in users:
        print("❌ Username already exists.")
        return

    password = input("Create Password: ")

    with open(USER_FILE, "a") as file:
        file.write(f"{username}|{hash_password(password)}\n")

    print("✅ Registration Successful!")

def login():
    users = load_users()

    username = input("Username: ")
    password = input("Password: ")

    attempts = 0

    while attempts < MAX_ATTEMPTS:

        if username in users and users[username] == hash_password(password):
            print("\n✅ Login Successful!")
            return

        attempts += 1

        if attempts == MAX_ATTEMPTS:
            print("\n🔒 Too many failed attempts!")
            print(f"Try again after {LOCK_TIME} seconds.")
            time.sleep(LOCK_TIME)
            return

        print(f"\n❌ Incorrect Credentials")
        print(f"Attempts Left: {MAX_ATTEMPTS-attempts}")

        password = input("Password: ")

while True:

    print("\n====== LOGIN ATTEMPT CONTROL SYSTEM ======")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        register()

    elif choice == "2":
        login()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid Choice!")