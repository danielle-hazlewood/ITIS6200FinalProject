import getpass
from argon2 import PasswordHasher
from datetime import datetime

migration_deadline = datetime(2026, 12, 30)

def checkmigration(cursor, conn):
    if datetime.now() >= migration_deadline:
        cursor.execute(""" 
            UPDATE users
            SET hashed_password = 'reset_required', reset_required = TRUE
            WHERE updated = false AND reset_required = FALSE 
        """)

        conn.commit()

def reset_password(username, cursor, conn):
    ph = PasswordHasher()
    password = getpass.getpass("Enter new password:")
    conform_password = getpass.getpass("Confirm new password:")

    if password != conform_password:
        print("Passwords do not match.")
        return False 

    if password < 6:
        print("Password must have at least 6 characters")
        return False 

    hashed_password = ph.hash(password)

    cursor.execute("""
        UPDATE users
        SET hashed_password = ?, updated = TRUE, salt = TRUE, failed_logins = 0, lockedtil = NULL, reset_required = FALSE
        WHERE username = ? and reset_required = TRUE
    """, (hashed_password, username))

    conn.commit()
    print("Password Reset")
    return True