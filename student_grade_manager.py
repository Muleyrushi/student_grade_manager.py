#Empty Dictionary
students = {}
#Display the options for user
while True:
    print("\n---- Student Grade Manager----")
    print("1.Add student")
    print("2.Update grade")
    print("3.View all students")
    print("4.Find student")
    print("5.Delete student details")
    print("6.Exit")
#Choose a options to work with    
    choice = input("choose an option (1-6): ")
#For Add student option
    if choice == "1":
        name = input("Student name: ")
        grade = int(input("Student grades: "))
        students[name] = grade
        print("Student added!")
#For Update grade option    
    elif choice == "2":
        name = input("Student name: ")
        if name in students:
            print("\nStudent details (name,grade)")
            print(name, "->", students[name])
            grade = int(input("New grades: "))
            students[name] = grade
            print("Student information updated!")
        else:
            print("Student not found!")
#For View all students option   
    elif choice == "3":
        if not students:
            print("No students found. Please add student information first.")
        else:
            print("\n All students:")
            for name, grade in students.items():
                print (name, "->", grade)
#For find sudent option                
    elif choice == "4":
        name = input("Student name: ")
        if name in students:
            print (name, 'grade: ', students[name])
        else:
            print("student not found!")
#For delete student details
    elif choice == "5":
        name = input("Studend name to be deleted: ")
        if name in students:
            del students[name]
            print("Student details removed from list")
        else:
            print("student details not found.")
    
#For exit option
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
