import sqlite3
import hashlib
import hmac
import getpass
from argon2 import PasswordHasher
from argon2.exceptions import VerificationError

ph = PasswordHasher()
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

username = input("Username: ")
password = getpass.getpass("Password: ")

cursor.execute(""" 
    SELECT hashed_password, updated
    FROM users
    WHERE username = ?
""", (username,))
user = cursor.fetchone()

if user is None: 
    print("Username or password is invaild.")
else:
    stored_hash, updated = user 
    if not updated:
        md5_hash = hashlib.md5(password.encode()).hexdigest()
        if hmac.compare_digest(md5_hash, stored_hash):
            new_hash = ph.hash(password)

            cursor.execute(""" 
                UPDATE users 
                SET hashed_password = ?, updated = TRUE, salt = TRUE 
                WHERE username = ?
            """, (new_hash, username))

            conn.commit()
            print("Successfully migrated password.")
            print("Successful Login")

        else: 
            print("Password or username invaild")

    else:
        try:
            ph.verify(stored_hash, password)
            print("Login Successful")
        except VerificationError:
            print("Password or username invalid.")
conn.close()