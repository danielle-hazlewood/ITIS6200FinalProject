import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute(""" 
    ALTER TABLE users 
    ADD COLUMN reset_required BOOLEAN DEFAULT FALSE
""")

conn.commit()
conn.close() 

print("Database updated.")