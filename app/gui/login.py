import json
import tkinter as tk
from tkinter import messagebox

from app.database.database import get_user_by_email, get_account
from app.cryptography.custom_crypt import CustomCrypt


def login_window():
    window = tk.Toplevel()
    window.title("User Login")
    window.geometry("400x300")

    # Window title
    title_label = tk.Label(
        window,
        text="Login to Your Account",
        font=("Arial", 18, "bold")
    )
    title_label.pack(pady=20)

    # Email
    tk.Label(window, text="Email:").pack()
    email_entry = tk.Entry(window)
    email_entry.pack()

    # Password
    tk.Label(window, text="Password:").pack()
    password_entry = tk.Entry(window, show="*")
    password_entry.pack()

        # Login function
    def login():
        email = email_entry.get().strip()
        password = password_entry.get()

        # Check empty fields
        if not email or not password:
            messagebox.showerror(
                "Login Error",
                "Please enter your email and password."
            )
            return

        # Find the user
        user = get_user_by_email(email)

        if user is None:
            messagebox.showerror(
                "Login Error",
                "User not found."
            )
            return

        # Get the encryption information
        account = get_account(user[0], "current")

        if account is None:
            messagebox.showerror(
                "Login Error",
                "Encryption information not found."
            )
            return

        # Convert the encryption key from JSON to a tuple
        encryption_key = tuple(json.loads(account[1]))
        salt = account[2]

        # Decrypt the stored password
        decrypted_password = CustomCrypt().decrypt(
            user[5],
            encryption_key,
            salt
        )

        # Compare passwords
        if password == decrypted_password:
            messagebox.showinfo(
                "Success",
                "Login successful!"
            )
        else:
            messagebox.showerror(
                "Login Error",
                "Incorrect password."
            )

    # Login button
    login_button = tk.Button(
        window,
        text="Login",
        command=login
    )
    login_button.pack(pady=20)