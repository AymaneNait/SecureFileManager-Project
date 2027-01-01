import tkinter as tk
from tkinter import messagebox

from app.database.database import add_user, get_user_by_email

def registration_window():
    window = tk.Toplevel()
    window.title("User Registration")
    window.geometry("400x450")

    # Window title
    title_label = tk.Label(
        window,
        text="Create an Account",
        font=("Arial", 18, "bold")
    )
    title_label.pack(pady=20)

    # Name
    tk.Label(window, text="Name:").pack()
    name_entry = tk.Entry(window)
    name_entry.pack()

    # First name
    tk.Label(window, text="First Name:").pack()
    first_name_entry = tk.Entry(window)
    first_name_entry.pack()

    # Email
    tk.Label(window, text="Email:").pack()
    email_entry = tk.Entry(window)
    email_entry.pack()

    # Gender
    tk.Label(window, text="Gender:").pack()
    gender_variable = tk.StringVar()
    gender_variable.set("Male")

    gender_menu = tk.OptionMenu(
        window,
        gender_variable,
        "Male",
        "Female"
    )
    gender_menu.pack()

    # Password
    tk.Label(window, text="Password:").pack()
    password_entry = tk.Entry(window, show="*")
    password_entry.pack()

    # Registration function
    def register():
        name = name_entry.get().strip()
        first_name = first_name_entry.get().strip()
        email = email_entry.get().strip()
        gender = gender_variable.get()
        password = password_entry.get()

        # Check if fields are empty
        if not name or not first_name or not email or not password:
            messagebox.showerror(
                "Registration Error",
                "Please fill in all fields."
            )
            return

        # Check email format
        if "@" not in email or "." not in email:
            messagebox.showerror(
                "Registration Error",
                "Please enter a valid email address."
            )
            return

        # Check if email already exists
        if get_user_by_email(email) is not None:
            messagebox.showerror(
                "Registration Error",
                "This email is already registered."
            )
            return

        # Save the user
        add_user(name, first_name, email, gender, password)

        messagebox.showinfo(
            "Success",
            "Your account has been created successfully!"
        )
       
       
    # Registration button
    register_button = tk.Button(
        window,
        text="Register",
        command=register
    )
    register_button.pack(pady=20)