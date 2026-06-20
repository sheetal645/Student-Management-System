students = []

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        student_id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        age = input("Enter Student Age: ")

        student = {
            "ID": student_id,
            "Name": name,
            "Age": age
        }

        students.append(student)
        print("Student Added Successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No Students Found!")
        else:
            print("\nStudent Records:")
            for student in students:
                print("--------------------")
                print("ID:", student["ID"])
                print("Name:", student["Name"])
                print("Age:", student["Age"])

    elif choice == "3":
        search_name = input("Enter Student Name to Search: ")

        found = False

        for student in students:
            if student["Name"].lower() == search_name.lower():
                print("\nStudent Found!")
                print("ID:", student["ID"])
                print("Name:", student["Name"])
                print("Age:", student["Age"])
                found = True

        if not found:
            print("Student Not Found!")

    elif choice == "4":
        delete_id = input("Enter Student ID to Delete: ")

        found = False

        for student in students:
            if student["ID"] == delete_id:
                students.remove(student)
                print("Student Deleted Successfully!")
                found = True
                break

        if not found:
            print("Student Not Found!")

    elif choice == "5":
        print("Thank You For Using Student Management System")
        break

    else:
        print("Invalid Choice! Please Try Again.")