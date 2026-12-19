import random
import time
import customtkinter as ctk
from tkinter import messagebox
from storage.database import create_connection
from security.secure_transfer import send_otp_email
from storage.security_logs import add_security_log


def generate_otp():
    return str(random.randint(100000, 999999)), time.time()


def is_valid(parent, entered, otp, created_at, ttl=60):

    if time.time() - created_at > ttl:
        messagebox.showerror("Error", "The verification code has expired.")
        return False

    if entered != otp:
        messagebox.showerror("Error", "Invalid verification code.")
        return False

    return True


def otp_popup(parent, generated_code, created_at, user_email, username):

    result = {"ok": False}

    popup = ctk.CTkToplevel(parent)
    popup.title("Enter Code")
    popup.geometry("380x280")
    popup.configure(fg_color="#050303")
    popup.grab_set()

    title = ctk.CTkLabel(
        popup,
        text="Enter Verification Code",
        font=("Arial", 18, "bold"),
        text_color="white"
    )
    title.pack(pady=(15, 5))

    subtitle = ctk.CTkLabel(
        popup,
        text="Check your email for the 6-digit code",
        text_color="gray"
    )
    subtitle.pack(pady=(0, 10))

    entry = ctk.CTkEntry(
        popup,
        width=220,
        height=35,
        justify="center",
        font=("Arial", 16)
    )
    entry.pack(pady=0)
    entry.focus_set()

    status = ctk.CTkLabel(popup, text="", text_color="red")
    status.pack()

    timer_label = ctk.CTkLabel(
        popup,
        text="Expires in 60s",
        text_color="gray"
    )
    timer_label.pack(pady=(0, 5))

    timer_job = {"id": ""}

    def start_timer():
        def update():
            elapsed = time.time() - created_at
            remaining = max(0, int(60 - elapsed))

            if remaining <= 0:
                timer_label.configure(
                    text="Code expired",
                    text_color="#e74c3c"
                )
                return

            timer_label.configure(
                text=f"Expires in {remaining}s",
                text_color="gray"
            )
            timer_job["id"] = popup.after(1000, update)
        update()

    def verify():
        entered = entry.get().strip()

        if is_valid(parent, entered, generated_code, created_at):
            add_security_log(username, "OTP verified successfully")
            result["ok"] = True
            popup.destroy()

    def resend_code():
        nonlocal generated_code, created_at

        remaining_time = 60 - (time.time() - created_at)

        if remaining_time > 0:
            messagebox.showwarning(
                "Code Still Active",
                f"Please wait {int(remaining_time)} seconds before requesting a new code."
            )
            return

        generated_code, created_at = generate_otp()
        send_otp_email(user_email, generated_code)

        if timer_job["id"]:
            popup.after_cancel(timer_job["id"])

        start_timer()

        timer_label.configure(
            text="New code sent!",
            text_color="#D4AF37"
        )

    btn = ctk.CTkButton(
        popup,
        text="Verify",
        width=140,
        height=35,
        fg_color="#D4AF37",
        hover_color="#B8962E",
        text_color="black",
        command=verify
    )
    btn.pack(pady=0)
    popup.bind("<Return>", lambda event: btn.invoke())

    resend_btn = ctk.CTkButton(
        popup,
        text="Resend Code",
        width=140,
        height=35,
        fg_color="#2b2b2b",
        hover_color="#3a3a3a",
        command=resend_code
    )
    resend_btn.pack(pady=(10, 0))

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
    start_timer()
    popup.wait_window()

    return result["ok"]


def email_send_popup(parent, username):

    result = {"ok": False, "otp": "", "created_at": 0.0, "email": ""}

    popup = ctk.CTkToplevel(parent)
    popup.title("Email Verification")
    popup.geometry("380x210")
    popup.configure(fg_color="#050303")
    popup.grab_set()

    title = ctk.CTkLabel(
        popup,
        text="Email Verification",
        font=("Arial", 18, "bold"),
        text_color="white"
    )
    title.pack(pady=(15, 5))

    subtitle = ctk.CTkLabel(
        popup,
        text="Enter your registered email to receive the code",
        text_color="gray"
    )
    subtitle.pack(pady=(0, 10))

    email_entry = ctk.CTkEntry(popup, width=250)
    email_entry.pack(pady=0)

    status = ctk.CTkLabel(popup, text="", text_color="red")
    status.pack()

    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT email FROM users WHERE username = ?", (username,))
    db_result = cursor.fetchone()
    conn.close()

    correct_email = db_result[0] if db_result else None

    def send_code():
        entered_email = email_entry.get().strip()

        if entered_email != correct_email:
            status.configure(text="Email is not correct")
            return

        otp, created_at = generate_otp()

        result["otp"] = otp
        result["created_at"] = created_at
        result["email"] = entered_email

        send_otp_email(entered_email, otp)

        result["ok"] = True
        popup.destroy()

    btn = ctk.CTkButton(
        popup,
        text="Send Code",
        width=140,
        height=35,
        fg_color="#D4AF37",
        hover_color="#B8962E",
        text_color="black",
        command=send_code
    )
    btn.pack(pady=0)
    popup.bind("<Return>", lambda event: btn.invoke())

    popup.update_idletasks()

    root = parent.winfo_toplevel()

    parent_x = root.winfo_rootx()
    parent_y = root.winfo_rooty()

    parent_width = root.winfo_width()
    parent_height = root.winfo_height()

    popup_width = popup.winfo_width()
    popup_height = popup.winfo_height()

    x = parent_x + (parent_width // 2) - (popup_width // 2) - 150
    y = parent_y + (parent_height // 2) - (popup_height // 2) - 74

    popup.geometry(f"+{x}+{y}")
    popup.wait_window()

    return result
