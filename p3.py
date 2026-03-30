import json
import hashlib
import os

FILE = "users.json"

def load():
    if not os.path.exists(FILE):
        return {}
    with open(FILE, "r") as f:
        return json.load(f)

def save(users):
    with open(FILE, "w") as f:
        json.dump(users, f)

def hash_pw(p):
    return hashlib.sha256(p.encode()).hexdigest()

users = load()

while True:
    print("\n1 Register  2 Login  3 Exit")
    c = input("Choice: ")

    if c == "1":
        u = input("Username: ")
        p = input("Password: ")
        users[u] = hash_pw(p)
        save(users)
        print("Registered")

    elif c == "2":
        u = input("Username: ")
        p = input("Password: ")

        if u in users and users[u] == hash_pw(p):
            print("Welcome,", u)
        else:
            print("Wrong details")

    elif c == "3":
        break