import tkinter as tk
from tkinter import messagebox

def register_student_gui():
    window = tk.Toplevel()
    window.title("Register Student")
    window.geometry("400x400")

    fields = {}
    labels = ["Full Name", "Password", "Level", "Faculty Code", "Department Code", "Admission Year"]
    for i, label in enumerate(labels):
        tk.Label(window, text=label).grid(row=i, column=0, padx=10, pady=5)
        entry = tk.Entry(window, show="*" if "Password" in label else None)
        entry.grid(row=i, column=1, padx=10, pady=5)
        fields[label] = entry

    def submit():
        name = fields["Full Name"].get()
        password = fields["Password"].get()
        level = fields["Level"].get()
        faculty = fields["Faculty Code"].get()
        department = fields["Department Code"].get()
        year = fields["Admission Year"].get()

        reg_number = generate_registration_number(faculty, department, year)
        with open(DATA_FILE, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([name, password, level, faculty, department, year, reg_number])

        messagebox.showinfo("Success", f"Registered! Your Reg Number is: {reg_number}")
        window.destroy()

    tk.Button(window, text="Submit", command=submit).grid(row=len(labels), column=0, columnspan=2, pady=20)

def student_login_gui():
    window = tk.Toplevel()
    window.title("Student Login")
    window.geometry("300x200")

    tk.Label(window, text="Reg Number").pack(pady=5)
    reg_entry = tk.Entry(window)
    reg_entry.pack()

    tk.Label(window, text="Password").pack(pady=5)
    pass_entry = tk.Entry(window, show="*")
    pass_entry.pack()

    def login():
        reg = reg_entry.get()
        pwd = pass_entry.get()
        with open(DATA_FILE, "r") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                if row[6] == reg and row[1] == pwd:
                    messagebox.showinfo("Welcome", f"Welcome {row[0]}!")
                    student_dashboard(row)
                    window.destroy()
                    return
        messagebox.showerror("Error", "Invalid credentials")

    tk.Button(window, text="Login", command=login).pack(pady=20)

def student_dashboard(student_data):
    dashboard = tk.Toplevel()
    dashboard.title("Student Dashboard")
    dashboard.geometry("350x250")

    tk.Label(dashboard, text=f"Welcome {student_data[0]}", font=("Arial", 14)).pack(pady=10)
    tk.Label(dashboard, text=f"Reg Number: {student_data[6]}").pack()
    tk.Label(dashboard, text=f"Level: {student_data[2]}").pack()
    tk.Label(dashboard, text=f"Faculty: {student_data[3]}").pack()
    tk.Label(dashboard, text=f"Department: {student_data[4]}").pack()

    def register_courses_gui():
        course_win = tk.Toplevel()
        course_win.title("Register Courses")
        course_win.geometry("300x200")

        tk.Label(course_win, text="Enter course codes (comma-separated):").pack(pady=10)
        course_entry = tk.Entry(course_win)
        course_entry.pack()

        def submit_courses():
            courses = course_entry.get()
            course_list = [c.strip().upper() for c in courses.split(",")]
            with open(COURSE_FILE, "a", newline="") as f:
                writer = csv.writer(f)
                writer.writerow([student_data[6], ",".join(course_list)])
            messagebox.showinfo("Success", "Courses registered!")
            course_win.destroy()

        tk.Button(course_win, text="Submit", command=submit_courses).pack(pady=10)

    tk.Button(dashboard, text="Register Courses", command=register_courses_gui).pack(pady=10)
    tk.Button(dashboard, text="Logout", command=dashboard.destroy).pack(pady=10)
