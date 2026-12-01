import sqlite3
import hashlib
import hmac
import getpass
from argon2 import PasswordHasher
from argon2.exceptions import VerificationError
from lockout import checklockout, failed_login, reset_login 
from reset import checkmigration, reset_password

ph = PasswordHasher()
maxattempts = 5
lockoutseconds = 120
conn = sqlite3.connect("users.db")
cursor = conn.cursor()
checkmigration(cursor, conn)
username = input("Username: ")
password = getpass.getpass("Password: ")

cursor.execute(""" 
    SELECT hashed_password, updated, failed_logins, lockedtil, reset_required
    FROM users
    WHERE username = ?
""", (username,))
user = cursor.fetchone()


if user is None: 
    print("Username or password is invaild.")
else:
    stored_hash, updated, failed_logins, lockedtil, reset_required = user 

    if reset_required:
        print("Deadline for migration has passed. Please reset your password.")
        conn.close()
        exit() 

    if checklockout(lockedtil):
        print("Account is locked. Try again later.")
        conn.close()
        
        exit()

    if lockedtil is not None:
        reset_login(username, cursor, conn)
        failed_logins = 0 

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
            failed_login(username, failed_logins, cursor, conn) 
            print("Password or username invaild")

    else:
        try:
            ph.verify(stored_hash, password)
            print("Login Successful")
        except VerificationError:
            failed_login(username, failed_logins, cursor, conn) 
            print("Password or username invalid.")

conn.close()