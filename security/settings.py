import os
import customtkinter as ctk
from tkinter import messagebox

from storage.database import create_connection
from security.hashing import verify_password, hash_password

DECRYPTED_DIR = "decrypted"


def show_settings(content_frame, username):
    for widget in content_frame.winfo_children():
        widget.destroy()

    title = ctk.CTkLabel(
        content_frame,
        text="Settings",
        font=("Arial", 28, "bold"),
        text_color="black"
    )
    title.pack(pady=20)

    subtitle = ctk.CTkLabel(
        content_frame,
        text=f"Logged in as: {username}",
        font=("Arial", 14),
        text_color="gray"
    )
    subtitle.pack(pady=(0, 20))

    # --- Security panel ---
    security_panel = ctk.CTkFrame(
        content_frame,
        fg_color="#f4f4f4",
        corner_radius=12
    )
    security_panel.pack(fill="x", padx=40, pady=10)

    security_title = ctk.CTkLabel(
        security_panel,
        text="Security",
        font=("Arial", 18, "bold"),
        text_color="black"
    )
    security_title.pack(pady=(15, 8))

    clear_btn = ctk.CTkButton(
        security_panel,
        text="Clear Decrypted Files",
        width=220,
        height=35,
        fg_color="#c0392b",
        hover_color="#a93226",
        text_color="white",
        command=clear_decrypted_files
    )
    clear_btn.pack(pady=(0, 15))

    # --- Account panel ---
    account_panel = ctk.CTkFrame(
        content_frame,
        fg_color="#f4f4f4",
        corner_radius=12
    )
    account_panel.pack(fill="x", padx=40, pady=10)

    account_title = ctk.CTkLabel(
        account_panel,
        text="Account",
        font=("Arial", 18, "bold"),
        text_color="black"
    )
    account_title.pack(pady=(15, 8))

    info_btn = ctk.CTkButton(
        account_panel,
        text="Show User Info",
        width=220,
        height=35,
        fg_color="#D4AF37",
        hover_color="#B8962E",
        text_color="black",
        command=lambda: show_user_info(content_frame, username)
    )
    info_btn.pack(pady=(0, 10))

    password_btn = ctk.CTkButton(
        account_panel,
        text="Change Password",
        width=220,
        height=35,
        fg_color="#2b2b2b",
        hover_color="#3a3a3a",
        text_color="white",
        command=lambda: change_password_popup(content_frame, username)
    )
    password_btn.pack(pady=(0, 15))


def clear_decrypted_files():
    if not os.path.exists(DECRYPTED_DIR):
        messagebox.showinfo("Info", "No decrypted files folder found.")
        return

    confirm = messagebox.askyesno(
        "Confirm",
        "Delete all decrypted files from the temporary folder?"
    )
    if not confirm:
        return

    try:
        for filename in os.listdir(DECRYPTED_DIR):
            file_path = os.path.join(DECRYPTED_DIR, filename)
            if os.path.isfile(file_path):
                os.remove(file_path)

        messagebox.showinfo("Success", "Decrypted files cleared successfully.")
    except Exception as e:
        messagebox.showerror("Error", f"Could not clear decrypted files.\n{e}")


def show_user_info(parent, username):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT username, email FROM users WHERE username = ?",
        (username,)
    )
    result = cursor.fetchone()
    conn.close()

    if not result:
        messagebox.showerror("Error", "User not found.")
        return

    db_username, email = result
    mfa_status = "Enabled" if email else "Not configured"

    popup = ctk.CTkToplevel(parent)
    popup.title("User Info")
    popup.geometry("420x240")
    popup.configure(fg_color="#050303")
    popup.grab_set()

    _center_popup(popup, parent, 420, 240)

    title = ctk.CTkLabel(
        popup,
        text="User Information",
        font=("Arial", 18, "bold"),
        text_color="white"
    )
    title.pack(pady=(18, 12))

    info_frame = ctk.CTkFrame(popup, fg_color="#1f1f1f", corner_radius=10)
    info_frame.pack(fill="both", expand=True, padx=20, pady=(0, 15))

    _info_row(info_frame, "Username", db_username)
    _info_row(info_frame, "Email", email if email else "Not set")
    _info_row(info_frame, "MFA", mfa_status)

    ok_btn = ctk.CTkButton(
        popup,
        text="OK",
        width=120,
        height=35,
        fg_color="#D4AF37",
        hover_color="#B8962E",
        text_color="black",
        command=popup.destroy
    )
    ok_btn.pack(pady=(0, 15))

    popup.bind("<Return>", lambda event: ok_btn.invoke())


def change_password_popup(parent, username):
    popup = ctk.CTkToplevel(parent)
    popup.title("Change Password")
    popup.geometry("420x320")
    popup.configure(fg_color="#050303")
    popup.grab_set()

    _center_popup(popup, parent, 420, 320)

    title = ctk.CTkLabel(
        popup,
        text="Change Password",
        font=("Arial", 18, "bold"),
        text_color="white"
    )
    title.pack(pady=(18, 8))

    subtitle = ctk.CTkLabel(
        popup,
        text="Enter your current password and choose a new one",
        text_color="gray"
    )
    subtitle.pack(pady=(0, 10))

    current_entry = ctk.CTkEntry(popup, width=250, show="*", placeholder_text="Current Password")
    current_entry.pack(pady=6)

    new_entry = ctk.CTkEntry(popup, width=250, show="*", placeholder_text="New Password")
    new_entry.pack(pady=6)

    confirm_entry = ctk.CTkEntry(popup, width=250, show="*", placeholder_text="Confirm New Password")
    confirm_entry.pack(pady=6)

    status = ctk.CTkLabel(popup, text="", text_color="#e74c3c")
    status.pack(pady=(4, 0))

    def submit():
        current_password = current_entry.get().strip()
        new_password = new_entry.get().strip()
        confirm_password = confirm_entry.get().strip()

        if not current_password or not new_password or not confirm_password:
            status.configure(text="Please fill in all fields.")
            return

        if new_password != confirm_password:
            status.configure(text="New passwords do not match.")
            return

        conn = create_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            (username,)
        )
        result = cursor.fetchone()

        if not result:
            conn.close()
            status.configure(text="User not found.")
            return

        stored_hash = result[0]

        if not verify_password(current_password, stored_hash):
            conn.close()
            status.configure(text="Current password is incorrect.")
            return

        new_hash = hash_password(new_password)

        cursor.execute(
            "UPDATE users SET password_hash = ? WHERE username = ?",
            (new_hash, username)
        )
        conn.commit()
        conn.close()

        popup.destroy()
        messagebox.showinfo("Success", "Password changed successfully.")

    btn_frame = ctk.CTkFrame(popup, fg_color="transparent")
    btn_frame.pack(pady=15)

    change_btn = ctk.CTkButton(
        btn_frame,
        text="Change Password",
        width=150,
        height=35,
        fg_color="#D4AF37",
        hover_color="#B8962E",
        text_color="black",
        command=submit
    )
    change_btn.pack(side="left", padx=6)

    cancel_btn = ctk.CTkButton(
        btn_frame,
        text="Cancel",
        width=120,
        height=35,
        fg_color="#2b2b2b",
        hover_color="#3a3a3a",
        text_color="white",
        command=popup.destroy
    )
    cancel_btn.pack(side="left", padx=6)

    popup.bind("<Return>", lambda event: change_btn.invoke())
    popup.bind("<Escape>", lambda event: popup.destroy())


def _info_row(parent, label_text, value_text):
    row = ctk.CTkFrame(parent, fg_color="transparent")
    row.pack(fill="x", padx=18, pady=6)

    label = ctk.CTkLabel(
        row,
        text=f"{label_text}:",
        width=110,
        anchor="w",
        font=("Arial", 13, "bold"),
        text_color="white"
    )
    label.pack(side="left")

    value = ctk.CTkLabel(
        row,
        text=value_text,
        anchor="w",
        font=("Arial", 13),
        text_color="lightgray"
    )
    value.pack(side="left", fill="x", expand=True)


def _center_popup(popup, parent, width, height):
    popup.update_idletasks()

    root = parent.winfo_toplevel()
    parent_x = root.winfo_rootx()
    parent_y = root.winfo_rooty()
    parent_width = root.winfo_width()
    parent_height = root.winfo_height()

    x = parent_x + (parent_width // 2) - (width // 2) - 50
    y = parent_y + (parent_height // 2) - (height // 2) - 50

    popup.geometry(f"{width}x{height}+{x}+{y}")
