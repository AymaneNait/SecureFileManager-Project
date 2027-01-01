import tkinter as tk

from app.gui.login import login_window
from app.gui.registration import registration_window


def main():
    root = tk.Tk()
    root.title("Secure File Manager")
    root.geometry("800x600")

    # Registration button
    register_button = tk.Button(
        root,
        text="Create an Account",
        command=registration_window
    )
    register_button.pack(pady=50)

    # Login button
    login_button = tk.Button(
        root,
        text="Login",
        command=login_window
    )
    login_button.pack(pady=20)

    root.mainloop()


if __name__ == "__main__":
    main()