import customtkinter as ctk
from tkinter import filedialog
import shutil
import os


def show_upload(content_frame):

    # Clear old content
    for widget in content_frame.winfo_children():
        widget.destroy()

    title = ctk.CTkLabel(
        content_frame,
        text="Upload Files",
        font=("Arial", 24, "bold"),
        text_color="black"
    )
    title.pack(pady=20)

    info = ctk.CTkLabel(
        content_frame,
        text="Here you will upload files to CloudSecure.",
        font=("Arial", 16),
        text_color="gray"
    )
    info.pack(pady=10)

    def select_file():
        file_path = filedialog.askopenfilename()

        if not file_path:
            return

        filename = os.path.basename(file_path)
        destination = os.path.join("uploads", filename)

        if not os.path.exists("uploads"):
            os.makedirs("uploads")

        if os.path.exists(destination):
            error = ctk.CTkLabel(
                content_frame,
                text=f"{filename} has already been uploaded.",
                text_color="red"
            )
            error.pack(pady=10)
            return

        shutil.copy(file_path, destination)

        success = ctk.CTkLabel(
            content_frame,
            text=f"{filename} uploaded successfully!",
            text_color="green"
        )
        success.pack(pady=10)

    upload_button = ctk.CTkButton(
        content_frame,
        text="Select File",
        command=select_file,
        width=200,
        height=40,
        fg_color="#D4AF37",
        hover_color="#B8962E",
        text_color="black"
    )
    upload_button.pack(pady=20)
