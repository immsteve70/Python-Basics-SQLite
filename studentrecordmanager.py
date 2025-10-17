import sqlite3

connection = sqlite3.connect("studentdata.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT
)
""")
connection.commit()

def add_student():
    name = input("Enter the name: ")
    age = int(input("Enter the age: "))
    course = input("Enter the course: ")

    cursor.execute("INSERT INTO students (name, age, course) VALUES (?, ?, ?)", (name, age, course))
    connection.commit()
    print(f"{name} added successfully!!\n")

def del_student():
    student_id = input("Enter the Student ID you want to delete: ")
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    connection.commit()
    print("Student deleted successfully!!\n")

def view_student():
    cursor.execute("SELECT * FROM STUDENTS")
    show = cursor.fetchall()
    for i in show:
        print(f"ID: {i[0]} | Name: {i[1]} | Age: {i[2]} | Course: {i[3]}\n")

def update_student():
    student_id = int(input("Enter the ID of the student you want to update: "))
    name = input("Enter new name: ")
    age = int(input("Enter new age: "))
    course = input("Enter new course: ")

    cursor.execute("UPDATE students SET name=?, age=?, course=? WHERE id=?", (name, age, course, student_id))
    connection.commit()
    print("Student record updated successfully!\n")

while True:
    print("=== STUDENT RECORD MANAGER ===")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    action = int(input("Choose your option (1-5): "))

    if action == 1:
        add_student()
    elif action == 2:
        view_student()
    elif action == 3:
        update_student()
    elif action == 4:
        del_student()
    elif action == 5:
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.\n")
        continue

connection.close()