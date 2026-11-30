import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute(""" 
    ALTER TABLE users
    ADD COLUMN failed_logins INTEGER DEFAULT 0
""")

cursor.execute(""" 
    ALTER TABLE users
    ADD COLUMN lockedtil DATETIME DEFAULT NULL
""")

conn.commit()
conn.close()

print("Database upadated.")