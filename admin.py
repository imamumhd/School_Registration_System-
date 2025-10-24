import tkinter as tk
from tkinter import messagebox

def admin_login_gui():
    window = tk.Toplevel()
    window.title("Admin Login")
    window.geometry("300x200")

    tk.Label(window, text="Username").pack(pady=5)
    user_entry = tk.Entry(window)
    user_entry.pack()

    tk.Label(window, text="Password").pack(pady=5)
    pass_entry = tk.Entry(window, show="*")
    pass_entry.pack()

    def login():
        user = user_entry.get()
        pwd = pass_entry.get()
        if user == "admin" and pwd == "admin123":
            messagebox.showinfo("Access Granted", "Welcome Admin!")
            admin_dashboard()
            window.destroy()
        else:
            messagebox.showerror("Access Denied", "Invalid credentials")

    tk.Button(window, text="Login", command=login).pack(pady=20)

def admin_dashboard():
    dashboard = tk.Toplevel()
    dashboard.title("Admin Dashboard")
    dashboard.geometry("300x250")

    tk.Label(dashboard, text="Welcome Admin", font=("Arial", 14)).pack(pady=10)

    def view_students_gui():
        win = tk.Toplevel()
        win.title("All Students")
        with open(DATA_FILE, "r") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                tk.Label(win, text=f"{row[6]} - {row[0]} - Level {row[2]}").pack()

    tk.Button(dashboard, text="View All Students", command=view_students_gui).pack(pady=5)
    tk.Button(dashboard, text="Logout", command=dashboard.destroy).pack(pady=20)
