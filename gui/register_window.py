import customtkinter as ctk
from tkinter import messagebox
from PIL import Image
from storage.database import create_connection
from security.hashing import hash_password


class RegisterWindow(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Register New User")

        width = 300
        height = 605

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        x = (screen_width // 2) - (width // 2) + 150
        y = (screen_height // 2) - (height // 2) - 10

        self.geometry(f"{width}x{height}+{x}+{y}")

        self.transient(parent)
        self.grab_set()
        self.lift()

        # Main Frame (centered)
        main_frame = ctk.CTkFrame(self, fg_color="transparent")
        main_frame.pack(expand=False)

        # Register Icon
        logo_image = ctk.CTkImage(
            light_image=Image.open("assets/register icon.png"),
            size=(200, 200)
        )
        logo_label = ctk.CTkLabel(main_frame, image=logo_image, text="")
        logo_label.pack(pady=(0, 0))

        # Title
        title = ctk.CTkLabel(
            main_frame,
            text="Create Account",
            font=("Arial", 26, "bold")
        )
        title.pack(pady=(0, 0))

        subtitle = ctk.CTkLabel(
            main_frame,
            text="Join CloudSecure to protect your files",
            font=("Arial", 14)
        )
        subtitle.pack(pady=(0, 20))

        # Username
        self.label_username = ctk.CTkLabel(main_frame, text="Username",)
        self.label_username.pack(pady=(2, 2))

        self.entry_username = ctk.CTkEntry(main_frame, width=250)
        self.entry_username.pack()

        # Email
        self.label_email = ctk.CTkLabel(main_frame, text="Email")
        self.label_email.pack(pady=(2, 2))

        self.entry_email = ctk.CTkEntry(main_frame, width=250)
        self.entry_email.pack()

        # Password
        self.label_password = ctk.CTkLabel(main_frame, text="Password")
        self.label_password.pack(pady=(2, 2))

        self.entry_password = ctk.CTkEntry(main_frame, show="*", width=250)
        self.entry_password.pack()

        # Confirm Password
        self.label_confirm = ctk.CTkLabel(main_frame, text="Confirm Password")
        self.label_confirm.pack(pady=(2, 2))

        self.entry_confirm = ctk.CTkEntry(main_frame, show="*", width=250)
        self.entry_confirm.pack()

        # Register Button
        self.register_button = ctk.CTkButton(
            main_frame,
            text="Register",
            width=150,
            height=37,
            fg_color="#D4AF37",
            hover_color="#B8962E",
            text_color="black",
            command=self.register_user
        )
        self.register_button.pack(pady=25)
        self.bind("<Return>", lambda event: self.register_button.invoke())

    def register_user(self):
        username = self.entry_username.get()
        password = self.entry_password.get()
        confirm = self.entry_confirm.get()
        email = self.entry_email.get()

        if not username or not password or not email:
            messagebox.showerror("Error", "Please fill all fields")
            return

        if not email or "@" not in email or "." not in email:
            messagebox.showerror("Error", "Please enter a valid email")
            return

        if password != confirm:
            messagebox.showerror("Error", "Passwords do not match")
            return

        password_hash = hash_password(password)

        # Database Connection
        conn = create_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO users (username, password_hash, email) VALUES (?, ?, ?)",
                           (username, password_hash, email))
            conn.commit()
            messagebox.showinfo("Success", "User registered successfully!")
            self.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"Username already exists.\n{e}")
        finally:
            conn.close()
