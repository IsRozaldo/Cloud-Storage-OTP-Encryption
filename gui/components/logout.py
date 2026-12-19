import customtkinter as ctk
import subprocess
import sys


def logout(parent):

    confirm = ctk.CTkToplevel(parent)
    confirm.title("Logout")
    confirm.geometry("300x110")
    confirm.grab_set()

    confirm.update_idletasks()

    width = 330
    height = 140

    parent_x = parent.winfo_x()
    parent_y = parent.winfo_y()

    # CUSTOM OFFSET
    x = parent_x + 262
    y = parent_y + 809

    confirm.geometry(f"{width}x{height}+{x}+{y}")

    label = ctk.CTkLabel(
        confirm,
        text="Are you sure you want to log out?",
        pady=15,
        font=("Arial", 14)
    )
    label.pack(pady=20)

    button_frame = ctk.CTkFrame(confirm)
    button_frame.pack(pady=10)

    yes_btn = ctk.CTkButton(
        button_frame,
        width=135,
        text="Yes",
        fg_color="#D4AF37",
        hover_color="#B8962E",
        text_color="black",
        command=lambda: confirm_logout(parent, confirm)
    )
    yes_btn.pack(side="left", padx=10)

    cancel_btn = ctk.CTkButton(
        button_frame,
        width=135,
        text="Cancel",
        fg_color="#D4AF37",
        hover_color="#B8962E",
        text_color="black",
        command=confirm.destroy
    )
    cancel_btn.pack(side="left", padx=10)


def confirm_logout(parent, confirm):

    confirm.destroy()
    subprocess.Popen([sys.executable] + sys.argv)
    parent.destroy()
