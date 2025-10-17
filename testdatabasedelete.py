import sqlite3

connection = sqlite3.connect("students.db")

cursor = connection.cursor()

cursor.execute("SELECT * FROM students")

show = cursor.fetchall()

for i in show:
    print(f"ID: {i[0]} | Name: {i[1]} | Age: {i[2]} | Course: {i[3]}")

student_id = int(input("Enter the ID of the student you want to delete: "))

cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))

connection.commit()
print("Student deleted successfully!")

connection.close()