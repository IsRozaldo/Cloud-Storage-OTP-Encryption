import os
from fileinput import filename
import customtkinter as ctk
from tkinter import messagebox
from gui.components.popups import confirm_delete_encrypted
from cryptography.fernet import Fernet
from security.hashing import verify_password
from storage.database import create_connection
from gui.components.popups import success_popup
from security.mfa import email_send_popup, otp_popup
from storage.security_logs import add_security_log

EDIT_BUTTONS = {}
DECRYPTED_FILES = {}
ENCRYPTED_DIR = "encrypted"
UPLOAD_DIR = "uploads"
DECRYPTED_DIR = "decrypted"


def load_key():
    return open("secret.key", "rb").read()


def decrypt_file_logic(encrypted_filename, username):
    key = load_key()
    fernet = Fernet(key)

    encrypted_path = os.path.join(ENCRYPTED_DIR, encrypted_filename)

    if not os.path.exists(DECRYPTED_DIR):
        os.makedirs(DECRYPTED_DIR)

    original_name = encrypted_filename[:-4] if encrypted_filename.endswith(".enc") else encrypted_filename
    decrypted_path = os.path.join(DECRYPTED_DIR, original_name)

    with open(encrypted_path, "rb") as file:
        encrypted_data = file.read()

    decrypted_data = fernet.decrypt(encrypted_data)

    with open(decrypted_path, "wb") as file:
        file.write(decrypted_data)

    add_security_log(username, f"Decrypted {encrypted_filename}")

    return decrypted_path


def unlock_edit(encrypted_filename, decrypted_path):
    DECRYPTED_FILES[encrypted_filename] = decrypted_path

    if encrypted_filename in EDIT_BUTTONS:
        EDIT_BUTTONS[encrypted_filename].configure(
            state="normal",
            fg_color="#D4AF37",
            hover_color="#B8962E",
            text_color="black"
        )


def encrypt_file(filename, username):

    key = load_key()
    fernet = Fernet(key)

    source_path = os.path.join(UPLOAD_DIR, filename)
    encrypted_name = filename + ".enc"
    destination_path = os.path.join(ENCRYPTED_DIR, encrypted_name)

    if not os.path.exists(ENCRYPTED_DIR):
        os.makedirs(ENCRYPTED_DIR)

    if os.path.exists(destination_path):
        return "exists"

    with open(source_path, "rb") as file:
        original_data = file.read()

    encrypted_data = fernet.encrypt(original_data)

    with open(destination_path, "wb") as file:
        file.write(encrypted_data)

    add_security_log(username, f"Encrypted {filename}")

    return "success"


def show_encrypted_files(content_frame, username):

    for widget in content_frame.winfo_children():
        widget.destroy()

    title = ctk.CTkLabel(
        content_frame,
        text="Encrypted Files",
        font=("Arial", 28, "bold"),
        text_color="black"
    )
    title.pack(pady=20)

    if not os.path.exists("encrypted"):
        os.makedirs("encrypted")

    files = os.listdir("encrypted")

    if not files:
        empty = ctk.CTkLabel(
            content_frame,
            text="No encrypted files yet.",
            text_color="gray"
        )
        empty.pack(pady=40)
        return

    for file in files:
        create_encrypt_card(content_frame, file, username)


def handle_edit(parent, filename, username):
    decrypted_path = DECRYPTED_FILES.get(filename)

    if not decrypted_path or not os.path.exists(decrypted_path):
        add_security_log(username, f"Edit blocked for file: {filename}")
        messagebox.showwarning(
            "File Locked",
            "Please decrypt the file first before editing it."
        )
        return

    add_security_log(username, f"Opened file in editor: {filename}")
    os.startfile(decrypted_path)


def create_encrypt_card(parent, filename, username):

    card = ctk.CTkFrame(
        parent,
        height=70,
        fg_color="#f4f4f4",
        corner_radius=10
    )
    card.pack(fill="x", padx=40, pady=10)

    file_label = ctk.CTkLabel(
        card,
        text=filename,
        compound="left",
        font=("Arial", 16),
        text_color="black"
    )

    file_label.pack(side="left", padx=20)

    button_frame = ctk.CTkFrame(card, fg_color="transparent")
    button_frame.pack(side="right", padx=20)

    edit_btn = ctk.CTkButton(
        button_frame,
        text="Edit File",
        width=80,
        fg_color="#555555",
        hover_color="#555555",
        text_color="white",
        state="disabled",
        command=lambda f=filename: handle_edit(parent, f, username)
    )
    edit_btn.pack(side="left", padx=5)

    EDIT_BUTTONS[filename] = edit_btn

    delete_button = ctk.CTkButton(
        button_frame,
        text="Delete",
        width=80,
        fg_color="#c0392b",
        hover_color="#a93226",
        command=lambda: confirm_delete_encrypted(
            parent,
            filename,
            lambda: show_encrypted_files(parent, username),
            username
        )
    )
    delete_button.pack(side="left", padx=5)

    decrypt_button = ctk.CTkButton(
        button_frame,
        text="Decrypt",
        width=80,
        fg_color="#05541a",
        hover_color="#097024",
        command=lambda: verify_password_popup(
            parent,
            username,
            filename)
    )
    decrypt_button.pack(side="left", padx=5)


def verify_password_popup(parent, username, filename):

    popup = ctk.CTkToplevel(parent)
    popup.title("Verify User")
    popup.geometry("380x217")
    popup.configure(fg_color="#050303")
    popup.grab_set()

    title = ctk.CTkLabel(
        popup,
        text="Verify Your Identity",
        font=("Arial", 18, "bold"),
        text_color="white"
    )
    title.pack(pady=(15, 5))

    subtitle = ctk.CTkLabel(
        popup,
        text="Enter your password to continue",
        text_color="gray"
    )
    subtitle.pack(pady=(0, 10))

    password_entry = ctk.CTkEntry(
        popup,
        placeholder_text="Password",
        show="*",
        width=220,
        height=35
    )
    password_entry.pack(pady=0)
    password_entry.focus_set()

    status = ctk.CTkLabel(
        popup,
        text="",
        text_color="#e74c3c"
    )
    status.pack()

    def on_verify():
        entered = password_entry.get()

        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            (username,)
        )
        result = cursor.fetchone()
        conn.close()

        if result is None:
            status.configure(text="User not found")
            return

        stored_hash = result[0]

        if verify_password(entered, stored_hash):
            popup.destroy()

            email_result = email_send_popup(parent, username)

            if not email_result["ok"]:
                return

            otp = email_result["otp"]
            created_at = email_result["created_at"]
            user_email = email_result["email"]

            if not otp_popup(parent, otp, created_at, user_email, username):
                return

            try:
                decrypted_path = decrypt_file_logic(filename, username)
                unlock_edit(filename, decrypted_path)

                success_popup(
                    parent,
                    "Success",
                    f"{filename} decrypted successfully."
                )

            except Exception as e:
                messagebox.showerror("Error", f"Decryption failed.\n{e}")

        else:
            status.configure(text="Incorrect password")

    verify_btn = ctk.CTkButton(
        popup,
        text="Verify",
        width=140,
        height=35,
        fg_color="#D4AF37",
        hover_color="#B8962E",
        text_color="black",
        command=on_verify
    )
    verify_btn.pack(pady=0)
    popup.bind("<Return>", lambda event: verify_btn.invoke())

    popup.update_idletasks()

    root = parent.winfo_toplevel()

    parent_x = root.winfo_rootx()
    parent_y = root.winfo_rooty()

    parent_width = root.winfo_width()
    parent_height = root.winfo_height()

    popup_width = popup.winfo_width()
    popup_height = popup.winfo_height()

    x = parent_x + (parent_width // 2) - (popup_width // 2) - 150
    y = parent_y + (parent_height // 2) - (popup_height // 2) - 70

    popup.geometry(f"+{x}+{y}")
    popup.wait_window()
