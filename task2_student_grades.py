
# Task 2: Student Grades

students = {
    "Rahul": "A",
    "Priya": "B",
    "Amit": "C"
}

while True:
    print("\n--- Student Grade Management ---")
    print("1. Add a new student")
    print("2. Update student grade")
    print("3. Display all student grades")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")

        if name in students:
            print("Student already exists!")
        else:
            grade = input("Enter student grade: ")
            students[name] = grade
            print("Student added successfully!")

    elif choice == "2":
        name = input("Enter student name: ")

        if name in students:
            grade = input("Enter updated grade: ")
            students[name] = grade
            print("Grade updated successfully!")
        else:
            print("Student not found!")

    elif choice == "3":
        print("\n--- All Student Grades ---")

        if students:
            for name, grade in students.items():
                print(name, ":", grade)
        else:
            print("No student records available.")

    elif choice == "4":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please try again.")
