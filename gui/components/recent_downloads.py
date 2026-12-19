import os
import customtkinter as ctk
from gui.components.popups import confirm_delete_downloads, show_file_details, preview_file, success_popup
from gui.components.storage import get_file_icon

DOWNLOAD_DIR = "downloads"


def show_recent_downloads(content_frame, username):

    for widget in content_frame.winfo_children():
        widget.destroy()

    title = ctk.CTkLabel(
        content_frame,
        text="Recent Downloads",
        font=("Arial", 28, "bold"),
        text_color="black"
    )
    title.pack(pady=20)

    if not os.path.exists(DOWNLOAD_DIR):
        os.makedirs(DOWNLOAD_DIR)

    files = os.listdir(DOWNLOAD_DIR)

    if not files:
        empty = ctk.CTkLabel(
            content_frame,
            text="No downloaded files yet.",
            text_color="gray",
            font=("Arial", 16)
        )
        empty.pack(pady=40)
        return

    for file in files:
        create_download_card(content_frame, file, username)


def create_download_card(parent, filename, username):

    card = ctk.CTkFrame(
        parent,
        height=70,
        fg_color="#f4f4f4",
        corner_radius=10
    )
    card.pack(fill="x", padx=40, pady=10)

    icon = get_file_icon(filename)

    file_label = ctk.CTkLabel(
        card,
        text=filename,
        image=icon,
        compound="left",
        font=("Arial", 16),
        text_color="black"
    )

    file_label.pack(side="left", padx=20)

    button_frame = ctk.CTkFrame(card, fg_color="transparent")
    button_frame.pack(side="right", padx=20)

    details_btn = ctk.CTkButton(
        button_frame,
        text="View Details",
        width=80,
        command=lambda: show_file_details(
            parent,
            filename,
            DOWNLOAD_DIR
        )
    )
    details_btn.pack(side="left", padx=5)

    preview_btn = ctk.CTkButton(
        button_frame,
        text="Preview",
        width=80,
        fg_color="#947922",
        hover_color="#B8962E",
        command=lambda: handle_preview(
            parent,
            filename,
            DOWNLOAD_DIR
        )
    )
    preview_btn.pack(side="left", padx=5)

    delete_button = ctk.CTkButton(
        button_frame,
        text="Delete",
        width=80,
        fg_color="#c0392b",
        hover_color="#a93226",
        command=lambda: confirm_delete_downloads(
            parent,
            filename,
            lambda: show_recent_downloads(parent, username),
            username
        )
    )
    delete_button.pack(side="left", padx=5)


def handle_preview(parent, filename, folder):

    encrypted_version = os.path.join("encrypted", filename + ".enc")

    if os.path.exists(encrypted_version):
        success_popup(
            parent,
            "Encrypted File",
            "This file is encrypted. Please decrypt it first."
        )
        return

    preview_file(parent, filename, folder)
