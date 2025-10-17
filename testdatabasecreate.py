import sqlite3

# Connect to the database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Ask user for input
name = input("Enter student name: ")
age = int(input("Enter student age: "))
course = input("Enter student course: ")

# Insert data using placeholders (to prevent SQL injection)
cursor.execute("INSERT INTO students (name, age, course) VALUES (?, ?, ?)", (name, age, course))

# Save and close
conn.commit()
print(f"Student {name} added successfully!")

conn.close()
