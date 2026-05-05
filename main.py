import sqlite3

connection = sqlite3.connect("students.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER,
        grade TEXT
    )
""")
connection.commit()

def add_student():
    name = input("Enter name: ")
    age = input("Enter age: ")
    grade = input("Enter grade: ")
    cursor.execute("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", (name, age, grade))
    connection.commit()
    print("Student added successfully!")

def view_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    if not students:
        print("No students found!")
        return
    print("\nAll Students:")
    for s in students:
        print(f"ID: {s[0]} | Name: {s[1]} | Age: {s[2]} | Grade: {s[3]}")

def search_student():
    print("\nSearch by:")
    print("1. ID")
    print("2. Name")
    search = input("Enter choice: ")
    if search == "1":
        id = input("Enter student ID: ")
        cursor.execute("SELECT * FROM students WHERE id=?", (id,))
    else:
        name = input("Enter student name: ")
        cursor.execute("SELECT * FROM students WHERE name=?", (name,))
    return cursor.fetchone()

def update_student():
    student = search_student()
    if not student:
        print("Student not found!")
        return
    print(f"\nFound: ID: {student[0]} | Name: {student[1]} | Age: {student[2]} | Grade: {student[3]}")
    print("(Press Enter to keep existing value)")
    name = input(f"New name ({student[1]}): ")
    age = input(f"New age ({student[2]}): ")
    grade = input(f"New grade ({student[3]}): ")
    if name == "": name = student[1]
    if age == "": age = student[2]
    if grade == "": grade = student[3]
    cursor.execute("UPDATE students SET name=?, age=?, grade=? WHERE id=?", (name, age, grade, student[0]))
    connection.commit()
    print("Student updated successfully!")

def delete_student():
    student = search_student()
    if not student:
        print("Student not found!")
        return
    print(f"\nFound: ID: {student[0]} | Name: {student[1]} | Age: {student[2]} | Grade: {student[3]}")
    confirm = input("Are you sure you want to delete? (yes/no): ")
    if confirm.lower() == "yes":
        cursor.execute("DELETE FROM students WHERE id=?", (student[0],))
        connection.commit()
        print("Student deleted successfully!")
    else:
        print("Delete cancelled!")

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        break
    else:
        print("Invalid choice! Please enter 1-5")

connection.close()
print("Goodbye!")