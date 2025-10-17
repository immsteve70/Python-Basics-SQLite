import sqlite3

connection = sqlite3.connect("students.db")

cursor = connection.cursor()

cursor.execute("SELECT * FROM students")

show = cursor.fetchall()

for i in show:
    print(f"ID: {i[0]} | Name: {i[1]} | Age: {i[2]} | Course: {i[3]}")

student_id = int(input("Enter the ID of the student you want to update: "))

name = input("Enter new name: ")
age = int(input("Enter new age: "))
course = input("Enter new course: ")

cursor.execute("""
UPDATE students
SET name = ?, age = ?, course = ?
WHERE id = ?
""", (name, age, course, student_id))

connection.commit()
print("Student updated successfully!")

connection.close()