import customtkinter as ctk
from tkinter import messagebox
from PIL import Image
from storage.database import create_connection
from security.hashing import verify_password
from gui.dashboard import DashboardWindow
from storage.security_logs import add_security_log


class LoginWindow(ctk.CTkToplevel):

    def __init__(self, parent):
        super().__init__(parent)

        self.title("Login - CloudSecure")

        width = 320
        height = 535

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        x = (screen_width // 2) - (width // 2) + 150
        y = (screen_height // 2) - (height // 2) - 10

        self.geometry(f"{width}x{height}+{x}+{y}")

        self.transient(parent)
        self.grab_set()
        self.lift()

        # Main Frame
        main_frame = ctk.CTkFrame(self, fg_color="transparent")
        main_frame.pack(expand="False")

        # Logo
        logo = ctk.CTkImage(
            light_image=Image.open("assets/login logo.png"),
            size=(250, 250)
        )

        logo_label = ctk.CTkLabel(main_frame, image=logo, text="")
        logo_label.pack(pady=(0, 0))

        # Title
        title = ctk.CTkLabel(
            main_frame,
            text="Welcome Back",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=(0, 0))

        subtitle = ctk.CTkLabel(
            main_frame,
            text="Login to CloudSecure",
            font=("Arial", 14)
        )
        subtitle.pack(pady=(0, 20))

        # Username
        username_label = ctk.CTkLabel(main_frame, text="Username")
        username_label.pack()

        self.username_entry = ctk.CTkEntry(main_frame, width=250)
        self.username_entry.pack(pady=(0, 5))

        # Password
        password_label = ctk.CTkLabel(main_frame, text="Password")
        password_label.pack()

        self.password_entry = ctk.CTkEntry(main_frame, show="*", width=250)
        self.password_entry.pack(pady=(0, 5))

        # Login Button
        login_button = ctk.CTkButton(
            main_frame,
            text="Login",
            width=150,
            height=37,
            fg_color="#D4AF37",
            hover_color="#B8962E",
            text_color="black",
            command=self.login_user
        )
        login_button.pack(pady=20)
        self.bind("<Return>", lambda event: login_button.invoke())

    def login_user(self):

        username = self.username_entry.get()
        password = self.password_entry.get()

        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT password_hash FROM users WHERE username = ?", (username,))
        result = cursor.fetchone()

        conn.close()

        if result is None:
            messagebox.showerror("Error", "User not found")
            return

        stored_hash = result[0]

        if verify_password(password, stored_hash):
            messagebox.showinfo("Success", "Login Successful!")
            add_security_log(username, "Logged in successfully")
            username_logged = username

            # Close login windows
            self.withdraw()

            # Close main window
            self.master.destroy()

            # Open dashboard
            dashboard = DashboardWindow(username_logged, stored_hash)
            dashboard.focus()
        else:
            messagebox.showerror("Error", "Incorrect password")
            add_security_log(username, "Failed login attempt")
