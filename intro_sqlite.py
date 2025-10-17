import sqlite3

# 1️⃣ Connect to a database (it will create one if it doesn't exist)
connection = sqlite3.connect("students.db")

# 2️⃣ Create a cursor (used to run SQL commands)
cursor = connection.cursor()

# 3️⃣ Create a table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT
)
""")

print("Database and table created successfully!")

# 4️⃣ Always commit and close
connection.commit()
connection.close()
