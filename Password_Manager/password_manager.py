import json
import os
from cryptography.fernet import Fernet

FILE_NAME = "passwords.json"
KEY_FILE = "key.key"

# ---------------- KEY MANAGEMENT ----------------

def generate_key():
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as f:
        f.write(key)

def load_key():
    return open(KEY_FILE, "rb").read()

if not os.path.exists(KEY_FILE):
    generate_key()

key = load_key()
fernet = Fernet(key)

# ---------------- FILE HANDLING ----------------

def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)

# ---------------- FEATURES ----------------

def add_password():
    website = input("Website: ")
    username = input("Username: ")
    password = input("Password: ")

    encrypted_password = fernet.encrypt(password.encode()).decode()

    data = load_data()
    data[website] = {
        "username": username,
        "password": encrypted_password
    }

    save_data(data)
    print("✅ Password saved securely!")

def view_passwords():
    data = load_data()

    if not data:
        print("No data found!")
        return

    for site, info in data.items():
        decrypted_password = fernet.decrypt(info["password"].encode()).decode()
        print(f"\n🌐 Website: {site}")
        print(f"👤 Username: {info['username']}")
        print(f"🔑 Password: {decrypted_password}")

def search_password():
    website = input("Enter website to search: ")
    data = load_data()

    if website in data:
        info = data[website]
        password = fernet.decrypt(info["password"].encode()).decode()

        print("\n🔍 Result Found:")
        print("Website:", website)
        print("Username:", info["username"])
        print("Password:", password)
    else:
        print("❌ Not found!")

def delete_password():
    website = input("Enter website to delete: ")
    data = load_data()

    if website in data:
        del data[website]
        save_data(data)
        print("🗑 Deleted successfully!")
    else:
        print("Not found!")

# ---------------- MENU ----------------

def menu():
    while True:
        print("\n===== PASSWORD MANAGER =====")
        print("1. Add Password")
        print("2. View Passwords")
        print("3. Search Password")
        print("4. Delete Password")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_password()
        elif choice == "2":
            view_passwords()
        elif choice == "3":
            search_password()
        elif choice == "4":
            delete_password()
        elif choice == "5":
            break
        else:
            print("Invalid choice!")

menu()