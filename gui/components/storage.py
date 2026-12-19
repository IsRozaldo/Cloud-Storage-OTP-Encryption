import customtkinter as ctk
import shutil
import os
from security.encryption import encrypt_file
from gui.components.popups import confirm_delete, success_popup
from PIL import Image


UPLOAD_DIR = "uploads"
DOWNLOAD_DIR = "downloads"


def get_file_category(filename):
    ext = os.path.splitext(filename)[1].lower()

    if ext == ".docx":
        return "Word"
    elif ext == ".pdf":
        return "PDF"
    elif ext == ".pptx":
        return "PowerPoint"
    else:
        return "Other"


def create_summary_card(parent, title, count, subtitle):
    card = ctk.CTkFrame(
        parent,
        width=180,
        height=110,
        fg_color="#f4f4f4",
        corner_radius=12,
        border_width=1,
        border_color="#D4AF37"
    )
    card.pack_propagate(False)

    title_label = ctk.CTkLabel(
        card,
        text=title,
        font=("Arial", 15, "bold"),
        text_color="black"
    )
    title_label.pack(pady=(14, 2))

    count_label = ctk.CTkLabel(
        card,
        text=str(count),
        font=("Arial", 28, "bold"),
        text_color="#D4AF37"
    )
    count_label.pack()

    subtitle_label = ctk.CTkLabel(
        card,
        text=subtitle,
        font=("Arial", 12),
        text_color="gray"
    )
    subtitle_label.pack(pady=(0, 10))

    return card


def download_file(parent, filename):

    if not os.path.exists(DOWNLOAD_DIR):
        os.makedirs(DOWNLOAD_DIR)

    source_path = os.path.join(UPLOAD_DIR, filename)
    destination_path = os.path.join(DOWNLOAD_DIR, filename)

    if os.path.exists(destination_path):
        success_popup(
            parent,
            "Already Downloaded",
            f"{filename} is already downloaded."
        )
        return

    shutil.copy(source_path, destination_path)

    success_popup(
        parent,
        "Download Complete",
        f"{filename} was successfully downloaded."
    )


def get_file_icon(filename):

    ext = os.path.splitext(filename)[1].lower()

    if ext == ".pdf":
        path = "assets/icons/pdf icon.png"

    elif ext in [".png", ".jpg", ".jpeg", ".gif"]:
        path = "assets/icons/photo icon.png"

    elif ext in [".doc", ".docx"]:
        path = "assets/icons/word icon.png"

    elif ext in [".pptx"]:
        path = "assets/icons/pptx icon.png"

    elif ext in [".zip", ".rar"]:
        path = "assets/icons/archive icon.png"

    elif ext in [".mp4", ".avi", ".mov"]:
        path = "assets/icons/video icon.png"

    else:
        path = "assets/icons/file icon.png"

    return ctk.CTkImage(
        light_image=Image.open(path),
        size=(28, 28)
    )


def show_storage(content_frame, username):

    for widget in content_frame.winfo_children():
        widget.destroy()

    title = ctk.CTkLabel(
        content_frame,
        text="My Storage",
        font=("Arial", 28, "bold"),
        text_color="black"
    )
    title.pack(pady=20)

    if not os.path.exists(UPLOAD_DIR):
        os.makedirs(UPLOAD_DIR)

    files = os.listdir(UPLOAD_DIR)

    summary_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
    summary_frame.pack(fill="x", padx=30, pady=(0, 20))

    counts = {
        "Word": 0,
        "PDF": 0,
        "PowerPoint": 0,
        "Other": 0
    }

    for file in files:
        category = get_file_category(file)
        counts[category] += 1

    cards = [
        ("Word Files", counts["Word"], ".docx documents"),
        ("PDF Files", counts["PDF"], ".pdf documents"),
        ("PowerPoint Files", counts["PowerPoint"], ".pptx presentations"),
        ("Other Files", counts["Other"], "all other types")
    ]

    for i, (card_title, count, subtitle) in enumerate(cards):
        card = create_summary_card(summary_frame, card_title, count, subtitle)
        card.grid(row=0, column=i, padx=10, sticky="nsew")

    for i in range(4):
        summary_frame.grid_columnconfigure(i, weight=1)

    if not files:
        empty = ctk.CTkLabel(
            content_frame,
            text="No files uploaded yet.",
            text_color="gray"
        )
        empty.pack(pady=40)
        return

    for file in files:
        create_file_card(content_frame, file, username)


def create_file_card(parent, filename, username):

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
        text_color="black",
    )

    file_label.pack(side="left", padx=10)

    button_frame = ctk.CTkFrame(card, fg_color="transparent")
    button_frame.pack(side="right", padx=20)

    download_btn = ctk.CTkButton(
        button_frame,
        text="Download",
        width=80,
        command=lambda: download_file(parent, filename)
    )
    download_btn.pack(side="left", padx=5)

    delete_btn = ctk.CTkButton(
        button_frame,
        text="Delete",
        width=80,
        fg_color="#c0392b",
        hover_color="#a93226",
        command=lambda: confirm_delete(
            parent,
            filename,
            lambda: show_storage(parent, username),
            username
        )
    )
    delete_btn.pack(side="left", padx=5)

    encrypt_btn = ctk.CTkButton(
        button_frame,
        text="Encrypt",
        width=80,
        fg_color="#947922",
        hover_color="#B8962E",
        command=lambda: handle_encrypt(
            parent,
            filename,
            lambda: show_storage(parent, username),
            username
        )
    )
    encrypt_btn.pack(side="left", padx=5)


def show_single_file(content_frame, filename, username):

    for widget in content_frame.winfo_children():
        widget.destroy()

    back_btn = ctk.CTkButton(
        content_frame,
        text="← Back to Storage",
        width=160,
        fg_color="#D4AF37",
        text_color="black",
        hover_color="#B8962E",
        command=lambda: show_storage(content_frame, username)
    )
    back_btn.pack(pady=(20, 10))

    title = ctk.CTkLabel(
        content_frame,
        text="Search Result",
        font=("Arial", 26, "bold"),
        text_color="black"
    )
    title.pack(pady=10)

    create_file_card(content_frame, filename, username)


def handle_encrypt(parent, filename, refresh_function, username):

    result = encrypt_file(filename, username)

    if result == "exists":
        success_popup(
            parent,
            "Already Encrypted",
            f"{filename} is already encrypted."
        )
        return

    success_popup(
        parent,
        "Encryption Complete",
        f"{filename} has been encrypted successfully."
    )

    refresh_function()
