import sqlite3
import hashlib 

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

with open("login.sql", "r") as file:
    cursor.executescript(file.read())

users = [
    ("bob", "password123"),
    ("pam", "password123!"),
    ("jan", "password!123"),
    ("alice", "fishes123"),
    ("john", "chickens")
]

for username, password in users:
    hashed_password = hashlib.md5(password.encode()).hexdigest()

    cursor.execute(""" 
        INSERT INTO USERS
        (username, hashed_password, updated, salt)
        VALUES (?, ?, FALSE, FALSE)
    """, (username, hashed_password))

conn.commit()
conn.close() 
print("Successfully created")