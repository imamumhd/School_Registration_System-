import tkinter as tk
from student import register_student_gui, student_login_gui
from admin import admin_login_gui

def main_menu():
    root = tk.Tk()
    root.title("School Registration System")
    root.geometry("400x300")

    tk.Label(root, text="Welcome to School Registration System", font=("Arial", 14)).pack(pady=20)

    tk.Button(root, text="Register Student", width=25, command=register_student_gui).pack(pady=5)
    tk.Button(root, text="Student Login", width=25, command=student_login_gui).pack(pady=5)
    tk.Button(root, text="Admin Login", width=25, command=admin_login_gui).pack(pady=5)
    tk.Button(root, text="Exit", width=25, command=root.quit).pack(pady=20)

    root.mainloop()

if __name__ == "__main__":
    main_menu()
