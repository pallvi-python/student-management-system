import mysql.connector
import os
password = os.getenv("DB_PASSWORD")
mydb = mysql.connector.connect(host = "localhost", user = "root", password = password,
                               database = "student_management")
if mydb.is_connected():
    print("Database connected successfully!")

def add_student():
    cursor = mydb.cursor()
    while True:
        try:
            student_id = int(input("Enter Student id: "))
        except ValueError:
            print("Enter numbers only!")
            return
        sql = "SELECT id FROM students WHERE id = %s"
        values = (student_id,)
        cursor.execute(sql, values)
        student = cursor.fetchone()
        if student:
            print("Student id already exists!")
            return
        while True:
            name = input("Enter student name: ").strip()
            if name == "":
                print("Name cannot be empty!")
                continue
            if not all (part.isalpha() for part in name.split()):
                print("Please enter a valid name")
                continue
            else:
                break
        while True:   
            course = input("Enter course: ").strip()
            if course == "":
                print("Course cannot be empty!")
                continue
            else:
                break
        while True:   
            city = input("Enter city: ").strip()
            if city == "":
                    print("City cannot be empty!")
                    continue
            if not all (part.isalpha() for part in city.split()):
                print("City must contain alphabets only!")
                continue
            else:
                break
        while True:
            try:
               marks = float(input("Enter marks: "))
            except ValueError:
                print("Please enters numbers only!")
                continue
            if marks <0 or marks> 100:
                print("Marks must be between 0 and 100!")
                continue
            else:
                break
        sql = "INSERT INTO students (name, course, city, marks) VALUES (%s, %s, %s, %s)"
        values = (name, course, city, marks)
        try:
            cursor.execute(sql, values)
            mydb.commit()
            print("Student added successfully!")
        except Exception as e:
            mydb.rollback()
            print("Database error: ",e)
            return
        choice = input("Add another student? (yes/no): ")
        if choice.lower() != "yes":
            break

def view_students():
    cursor = mydb.cursor()
    cursor.execute("SELECT * FROM students")
    result = cursor.fetchall()
    if not result:
        print("No student found!")
        return
    for student in result:
        print(student)

def search_student():
    cursor = mydb.cursor()
    print("1. Search by ID")
    print("2. Search by Name")
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter numbers only!")
        return
    if choice ==1:
        try: 
            student_id = int(input("Enter student id: "))
        except ValueError:
            print("Enter numbers only!")
            return
        sql = "SELECT * FROM students WHERE id = %s"
        value = (student_id,)
        cursor.execute(sql, value)
        result = cursor.fetchone()
        if result:
            print("Student found: ", result)
        else:
            print("Student not found!")
    elif choice == 2:
        while True:
            name = input("Enter student name: ").strip()
            if name == "":
                print("Please enter a valid name!")
            elif not all (part.isalpha() for part in name.split()):
                print("Please enter a valid name")
            else:
                break
        sql = "SELECT * FROM students WHERE name = %s"
        value = (name,)
        cursor.execute(sql, value)
        result = cursor.fetchall()
        if result:
            for row in result:
                print("Student found: ", row)
        else:
            print("Student not found!")
    else:
        print("Invalid choice!")
               
def update_student():
    cursor = mydb.cursor()
    try:
        student_id = int(input("Enter student id: "))
    except ValueError:
        print("Enter numbers only!")
        return
    sql = "SELECT id FROM students WHERE id = %s"
    values = (student_id,)
    cursor.execute(sql, values)
    student = cursor.fetchone()
    if not student:
        print("Student not found!")
        return
    print("1. Update Name")
    print("2. Update City")
    print("3. Update Course")
    print("4. Update Marks")
    print("5. Update all details")
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Enter numbers only!")
        return
    if choice == 1:
        while True:   
            new_name = input("Enter new name: ").strip()
            if new_name == "":
                print("Name cannot be empty!")
                continue
            if not all (part.isalpha() for part in new_name.split()):
                print("Name must contain alphabets only!")
                continue
            else:
                break
        sql = "UPDATE students SET name = %s WHERE id = %s"
        values = (new_name, student_id)
    elif choice == 2:
        while True:
            new_city = input("Enter new city: ")
            if new_city == "":
                print("City cannot be empty!")
                continue
            if not all (part.isalpha for part in new_city.split()):
                print("City must contain alphabets only!")
                continue
            else:
                break
        sql = "UPDATE students SET city = %s WHERE id = %s"
        values = (new_city, student_id)
    elif choice == 3:
        while True:
            new_course = input("Enter new course: ")
            if new_course == "":
                print("Course cannot be empty")
                continue
            else:
                break
        sql = "UPDATE students SET course = %s WHERE id = %s"
        values = (new_course, student_id)
    elif choice == 4:
        while True:
            try:
                new_marks = float(input("Enter new marks: "))
            except ValueError:
                print("Enter numbers only!")
            if new_marks <0 or new_marks>100:
                print("Marks must be between 0 and 100")
                continue
            else:
                break
        sql = "UPDATE students SET marks = %s WHERE id = %s"
        values = (new_marks, student_id)
    elif choice == 5:
        while True:   
            new_name = input("Enter new name: ").strip()
            if new_name == "":
                print("Name cannot be empty!")
                continue
            if not all (part.isalpha() for part in new_name.split()):
                print("Name must contain alphabets only!")
                continue
            else:
                break
        while True:
            new_city = input("Enter new city: ")
            if new_city == "":
                print("City cannot be empty!")
                continue
            if not all (part.isalpha() for part in new_city.split()):
                print("City must contain alphabets only!")
                continue
            else:
                break
        while True:
            new_course = input("Enter new course: ")
            if new_course == "":
                print("Course cannot be empty")
                continue
            else:
                break
        while True:
            try:
                new_marks = float(input("Enter new marks: "))
            except ValueError:
                print("Enter numbers only!")
            if new_marks <0 or new_marks>100:
                print("Marks must be between 0 and 100")
                continue
            else:
                break
        sql = "UPDATE students SET name = %s, city = %s, course = %s, marks = %s WHERE id = %s"
        values = (new_name, new_city, new_course, new_marks, student_id)
    else:
        print("Invalid choice!")
        return
    cursor.execute(sql, values)
    mydb.commit()
    print("Student updated successfully!")
    
def delete_student():
    try:
        cursor = mydb.cursor()
        try:
           student_id = int(input("Enter student id: "))
        except ValueError:
            print("please enter numbers only!")
            return
        sql = "SELECT id FROM students WHERE id = %s"
        value = (student_id,)
        cursor.execute(sql, value)
        student = cursor.fetchone()
        if student:
            confirm = input("Are you sure to want to delete this student? (yes/no: )").lower().strip()
            print("Your confirmation is: ", confirm)
            if confirm == "yes":
                sql = "DELETE FROM students WHERE id = %s"
                cursor.execute(sql, value)
                mydb.commit()
                print("Student deleted successfully!")
            elif confirm == "no":
                print("Deletion cancelled!")
            else:
                print("Invalid choice!")
        else:
            print("Student not found!")
    except ValueError:
        print("Enter numbers only!")
    except Exception as e:
        mydb.rollback()
        print("Error occured: ", e)
    finally:
        cursor.close()
        
def sort_students():
    print("1. Sorting by Marks (lowest to highest)")
    print("2. Sorting by Marks (highest to lowest)")
    print("3. Sorting by Name (A to Z)")
    print("4. Sorting by Name (Z to A)")
    cursor = mydb.cursor()
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Enter numbers only!")
        return
    if choice == 1:
        sql = "SELECT * FROM students ORDER BY marks ASC"
        cursor.execute(sql)
    elif choice == 2:
        sql = "SELECT * FROM students ORDER BY marks DESC"
        cursor.execute(sql)
    elif choice == 3:
        sql = "SELECT * FROM students ORDER BY name ASC"
        cursor.execute(sql)
    elif choice ==4:
        sql = "SELECT * FROM students ORDER BY name DESC"
        cursor.execute(sql)
    else:
        print("Invalid choice!")
        return
    records = cursor.fetchall()
    for row in records:
        print(row)

def student_statistics():
    cursor = mydb.cursor()
    print("1. Total Students")
    print("2. Highest marks")
    print("3. Lowest marks")
    print("4. Average marks")
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Enter numbers only!")
        return
    if choice == 1:
        sql = "SELECT COUNT(*) AS total_students FROM students"
        cursor.execute(sql)
    elif choice == 2:
        sql = "SELECT Max(marks) FROM students"
        cursor.execute(sql)
    elif choice ==3:
        sql = "SELECT Min(marks) FROM students"
        cursor.execute(sql)
    elif choice ==4:
            sql = "SELECT avg(marks) FROM students "
            cursor.execute(sql)
    else:
        print("Invalid choice!")
    result = cursor.fetchone()
    print(result)

while True:
    print("\n--- STUDENT MANAGEMENT SYSTEM---")
    print("1. Add Student")
    print("2. View Student")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Sorting Students by marks")
    print("7. Student Statistics")
    print("8. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_student()
        elif choice == 2:
            search_student()
        elif choice == 4:
            update_student()
        elif choice == 5:
            delete_student()
        elif choice == 6:
            sort_students()
        elif choice == 7:
            student_statistics()
        elif choice == 8:
            print("ThankYou!")
            break
        else:
            print("Invalid choice")
    except ValueError :
        print("Please enter numbers only!")
