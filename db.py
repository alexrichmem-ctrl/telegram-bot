import sqlite3 

conn=sqlite3.connect("users.db")
cursor=conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS USERS(
            id INTEGER PRIMARY KEY,
            name TEXT,
            age INTEGER
            )

""")
cursor.execute("INSERT INTO users (name,age) VALUES(?,?)",("Анна",14))

conn.commit()