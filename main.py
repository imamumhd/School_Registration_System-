from student import register_student, view_students, student_login, register_courses
from admin import admin_login, search_student, delete_student, reset_password

def main_menu():
    while True:
        print("\n📘 School Registration System")
        print("1. Register Student")
        print("2. Student Login")
        print("3. Admin Login")
        print("4. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            register_student()
        elif choice == "2":
            student = student_login()
            if student:
                student_menu(student)
        elif choice == "3":
            if admin_login():
                admin_menu()
        elif choice == "4":
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid option. Try again.")

def student_menu(student):
    while True:
        print("\n👨‍🎓 Student Menu")
        print("1. View Profile")
        print("2. Register Courses")
        print("3. Logout")

        choice = input("Select an option: ")

        if choice == "1":
            print(f"\nName: {student[0]}")
            print(f"Level: {student[2]}")
            print(f"Faculty: {student[3]}")
            print(f"Department: {student[4]}")
            print(f"Year: {student[5]}")
            print(f"Reg Number: {student[6]}")
        elif choice == "2":
            register_courses(student[6])
        elif choice == "3":
            print("Logging out...")
            break
        else:
            print("Invalid option.")

def admin_menu():
    while True:
        print("\n🛡️ Admin Menu")
        print("1. View All Students")
        print("2. Search Student")
        print("3. Delete Student")
        print("4. Reset Password")
        print("5. Logout")

        choice = input("Select an option: ")

        if choice == "1":
            view_students()
        elif choice == "2":
            search_student()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            reset_password()
        elif choice == "5":
            print("Logging out...")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main_menu()
