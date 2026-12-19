import customtkinter as ctk
from datetime import datetime
from docx import Document
import fitz
import os
from io import BytesIO
from PIL import Image
from storage.security_logs import add_security_log


def success_popup(parent, title, message):

    popup = ctk.CTkToplevel()
    popup.title(title)
    popup.geometry("340x140")
    popup.grab_set()

    popup.configure(fg_color="#050303")

    label = ctk.CTkLabel(
        popup,
        text=message,
        text_color="white",
        font=("Arial", 15, "bold"),
        wraplength=280
    )
    label.pack(pady=25)

    ok_btn = ctk.CTkButton(
        popup,
        text="OK",
        width=140,
        height=35,
        fg_color="#D4AF37",
        hover_color="#B8962E",
        text_color="black",
        command=popup.destroy
    )
    ok_btn.pack()
    popup.bind("<Return>", lambda event: ok_btn.invoke())

    popup.update_idletasks()

    parent_x = parent.winfo_rootx()
    parent_y = parent.winfo_rooty()

    parent_width = parent.winfo_width()
    parent_height = parent.winfo_height()

    popup_width = popup.winfo_width()
    popup_height = popup.winfo_height()

    x = parent_x + (parent_width // 2) - (popup_width // 2) - 250
    y = parent_y + (parent_height // 2) - (popup_height // 2) - 75

    popup.geometry(f"+{x}+{y}")


def confirm_delete(parent, filename, refresh_function, username):

    popup = ctk.CTkToplevel(parent)
    popup.title("Delete File")
    popup.geometry("360x180")
    popup.grab_set()

    popup.configure(fg_color="#050303")

    label = ctk.CTkLabel(
        popup,
        text=f"Delete '{filename}'?",
        text_color="white",
        font=("Arial", 16, "bold")
    )
    label.pack(pady=(30, 10))

    subtitle = ctk.CTkLabel(
        popup,
        text="This action cannot be undone.",
        text_color="gray"
    )
    subtitle.pack()

    button_frame = ctk.CTkFrame(
        popup,
        fg_color="transparent"
    )
    button_frame.pack(pady=25)

    delete_btn = ctk.CTkButton(
        button_frame,
        text="Delete",
        width=120,
        height=52,
        fg_color="#D4AF37",
        hover_color="#B8962E",
        text_color="black",
        command=lambda: delete_callback(
            popup,
            filename,
            refresh_function,
            username
        )
    )
    delete_btn.pack(side="left", padx=10)
    popup.bind("<Return>", lambda event: delete_btn.invoke())

    cancel_btn = ctk.CTkButton(
        button_frame,
        text="Cancel",
        width=120,
        height=52,
        fg_color="#2b2b2b",
        hover_color="#3a3a3a",
        command=popup.destroy
    )
    cancel_btn.pack(side="left", padx=10)

    popup.update_idletasks()

    parent_x = parent.winfo_rootx()
    parent_y = parent.winfo_rooty()

    parent_width = parent.winfo_width()
    parent_height = parent.winfo_height()

    popup_width = popup.winfo_width()
    popup_height = popup.winfo_height()

    x = parent_x + (parent_width // 2) - (popup_width // 2) - 250
    y = parent_y + (parent_height // 2) - (popup_height // 2) - 75

    popup.geometry(f"+{x}+{y}")


def confirm_delete_downloads(parent, filename, refresh_function, username):

    popup = ctk.CTkToplevel(parent)
    popup.title("Delete File")
    popup.geometry("360x180")
    popup.grab_set()
    popup.configure(fg_color="#050303")

    label = ctk.CTkLabel(
        popup,
        text=f"Delete '{filename}'?",
        text_color="white",
        font=("Arial", 16, "bold")
    )
    label.pack(pady=(30, 10))

    subtitle = ctk.CTkLabel(
        popup,
        text="This action cannot be undone.",
        text_color="gray"
    )
    subtitle.pack()

    button_frame = ctk.CTkFrame(
        popup,
        fg_color="transparent"
    )
    button_frame.pack(pady=25)

    delete_btn = ctk.CTkButton(
        button_frame,
        text="Delete",
        width=120,
        height=52,
        fg_color="#D4AF37",
        hover_color="#B8962E",
        text_color="black",
        command=lambda: delete_download(
            popup,
            filename,
            refresh_function,
            username
        )
    )
    delete_btn.pack(side="left", padx=10)
    popup.bind("<Return>", lambda event: delete_btn.invoke())

    cancel_btn = ctk.CTkButton(
        button_frame,
        text="Cancel",
        width=120,
        height=52,
        fg_color="#2b2b2b",
        hover_color="#3a3a3a",
        command=popup.destroy
    )
    cancel_btn.pack(side="left", padx=10)

    popup.update_idletasks()

    parent_x = parent.winfo_rootx()
    parent_y = parent.winfo_rooty()

    parent_width = parent.winfo_width()
    parent_height = parent.winfo_height()

    popup_width = popup.winfo_width()
    popup_height = popup.winfo_height()

    x = parent_x + (parent_width // 2) - (popup_width // 2) - 250
    y = parent_y + (parent_height // 2) - (popup_height // 2) - 75

    popup.geometry(f"+{x}+{y}")


def confirm_delete_encrypted(parent, filename, refresh_function, username):

    popup = ctk.CTkToplevel(parent)
    popup.title("Delete File")
    popup.geometry("360x180")
    popup.grab_set()
    popup.configure(fg_color="#050303")

    label = ctk.CTkLabel(
        popup,
        text=f"Delete '{filename}'?",
        text_color="white",
        font=("Arial", 16, "bold")
    )
    label.pack(pady=(30, 10))

    subtitle = ctk.CTkLabel(
        popup,
        text="This action cannot be undone.",
        text_color="gray"
    )
    subtitle.pack()

    button_frame = ctk.CTkFrame(
        popup,
        fg_color="transparent"
    )
    button_frame.pack(pady=25)

    delete_btn = ctk.CTkButton(
        button_frame,
        text="Delete",
        width=120,
        height=52,
        fg_color="#D4AF37",
        hover_color="#B8962E",
        text_color="black",
        command=lambda: delete_encrypted_file(
            popup,
            filename,
            refresh_function,
            username
        )
    )
    delete_btn.pack(side="left", padx=10)
    popup.bind("<Return>", lambda event: delete_btn.invoke())

    cancel_btn = ctk.CTkButton(
        button_frame,
        text="Cancel",
        width=120,
        height=52,
        fg_color="#2b2b2b",
        hover_color="#3a3a3a",
        command=popup.destroy
    )
    cancel_btn.pack(side="left", padx=10)

    popup.update_idletasks()

    parent_x = parent.winfo_rootx()
    parent_y = parent.winfo_rooty()

    parent_width = parent.winfo_width()
    parent_height = parent.winfo_height()

    popup_width = popup.winfo_width()
    popup_height = popup.winfo_height()

    x = parent_x + (parent_width // 2) - (popup_width // 2) - 250
    y = parent_y + (parent_height // 2) - (popup_height // 2) - 75

    popup.geometry(f"+{x}+{y}")


def delete_callback(popup, filename, refresh_function, username):

    upload_path = os.path.join("uploads", filename)
    download_path = os.path.join("downloads", filename)
    encrypted_path = os.path.join("encrypted", filename)

    if os.path.exists(upload_path):
        os.remove(upload_path)

        add_security_log(
            username,
            f"Deleted uploaded file: {filename}"
        )

    if os.path.exists(download_path):
        os.remove(download_path)

        add_security_log(
            username,
            f"Deleted downloaded file: {filename}"
        )

    if os.path.exists(encrypted_path):
        os.remove(encrypted_path)

        add_security_log(
            username,
            f"Deleted encrypted file: {filename}"
        )
    popup.destroy()
    refresh_function()


def delete_download(popup, filename, refresh_function, username):

    file_path = os.path.join("downloads", filename)

    if os.path.exists(file_path):
        os.remove(file_path)

    add_security_log(
        username,
        f"Deleted downloaded file: {filename}"
    )

    popup.destroy()
    refresh_function()


def delete_encrypted_file(popup, filename, refresh_function, username):

    file_path = os.path.join("encrypted", filename)

    if os.path.exists(file_path):
        os.remove(file_path)

    add_security_log(
        username,
        f"Deleted encrypted file: {filename}"
    )

    popup.destroy()
    refresh_function()


def show_file_details(parent, filename, folder_path):

    popup = ctk.CTkToplevel(parent)
    popup.title("File Details")
    popup.geometry("380x358")
    popup.grab_set()
    popup.configure(fg_color="#050303")

    file_path = os.path.join(folder_path, filename)
    timestamp = os.path.getmtime(file_path)

    added_time = datetime.fromtimestamp(timestamp).strftime(
        "%H:%M | %d %b %Y"
    )

    size_bytes = os.path.getsize(file_path)
    size_mb = round(size_bytes / (1024 * 1024), 2)

    ext = os.path.splitext(filename)[1].upper()

    title = ctk.CTkLabel(
        popup,
        text="File Details",
        font=("Arial", 20, "bold"),
        text_color="white"
    )
    title.pack(pady=(20, 15))

    info = [
        f"Name: {filename}",
        f"Type: {ext} File",
        f"Size: {size_mb} MB",
        f"Location: {folder_path}",
        f"Downloaded On: {added_time}",
        "Status: Ready to Preview"
    ]

    for line in info:
        lbl = ctk.CTkLabel(
            popup,
            text=line,
            font=("Arial", 14),
            text_color="white",
            anchor="w"
        )
        lbl.pack(fill="x", padx=25, pady=4)

    ok_btn = ctk.CTkButton(
        popup,
        text="OK",
        width=150,
        height=35,
        fg_color="#D4AF37",
        hover_color="#B8962E",
        text_color="black",
        command=popup.destroy
    )
    ok_btn.pack(pady=20)
    popup.bind("<Return>", lambda event: ok_btn.invoke())

    popup.update_idletasks()

    root = parent.winfo_toplevel()

    parent_x = root.winfo_rootx()
    parent_y = root.winfo_rooty()

    parent_width = root.winfo_width()
    parent_height = root.winfo_height()

    popup_width = popup.winfo_width()
    popup_height = popup.winfo_height()

    x = parent_x + (parent_width // 2) - (popup_width // 2) - 140
    y = parent_y + (parent_height // 2) - (popup_height // 2) - 150

    popup.geometry(f"+{x}+{y}")


def preview_file(parent, filename, folder_path):

    popup = ctk.CTkToplevel(parent)
    popup.title("File Preview")
    popup.geometry("560x760")
    popup.grab_set()
    popup.configure(fg_color="#050303")

    file_path = os.path.join(folder_path, filename)
    ext = os.path.splitext(filename)[1].lower()

    # PDF File Preview
    if ext == ".pdf":
        doc = fitz.open(file_path)

        total_pages = len(doc)
        current_page = 0

        title = ctk.CTkLabel(
            popup,
            text=filename,
            font=("Arial", 18, "bold"),
            text_color="white"
        )
        title.pack(pady=10)

        image_label = ctk.CTkLabel(popup, text="")
        image_label.pack(pady=10)

        page_label = ctk.CTkLabel(
            popup,
            text="",
            font=("Arial", 14),
            text_color="white"
        )
        page_label.pack(pady=5)

        def render_page():

            nonlocal current_page
            page = doc.load_page(current_page)
            pix = page.get_pixmap()

            img = Image.frombytes(
                "RGB",
                (pix.width, pix.height),
                pix.samples
            )

            preview = ctk.CTkImage(
                light_image=img,
                size=(420, 540)
            )

            image_label.configure(image=preview)
            image_label.image = preview

            page_label.configure(
                text=f"Page {current_page + 1} / {total_pages}"
            )

        def next_page():

            nonlocal current_page
            if current_page < total_pages - 1:
                current_page += 1
                render_page()

        def prev_page():
            nonlocal current_page
            if current_page > 0:
                current_page -= 1
                render_page()

        nav_frame = ctk.CTkFrame(
            popup,
            fg_color="transparent"
        )
        nav_frame.pack(pady=10)

        prev_btn = ctk.CTkButton(
            nav_frame,
            text="Prev",
            width=100,
            height=30,
            fg_color="#2b2b2b",
            hover_color="#B8962E",
            command=prev_page
        )
        prev_btn.pack(side="left", padx=10)

        next_btn = ctk.CTkButton(
            nav_frame,
            text="Next",
            width=100,
            height=30,
            fg_color="#D4AF37",
            hover_color="#B8962E",
            text_color="black",
            command=next_page
        )
        next_btn.pack(side="left", padx=10)

        ok_btn = ctk.CTkButton(
            popup,
            text="OK",
            width=120,
            height=42,
            fg_color="#D4AF37",
            hover_color="#B8962E",
            text_color="black",
            command=lambda: close_popup()
        )
        ok_btn.pack(pady=15)
        popup.bind("<Return>", lambda event: ok_btn.invoke())

        def close_popup():
            doc.close()
            popup.destroy()

        render_page()

    # Word File Preview
    elif ext == ".docx":

        title = ctk.CTkLabel(
            popup,
            text=filename,
            font=("Arial", 18, "bold"),
            text_color="white"
        )
        title.pack(pady=10)

        container = ctk.CTkScrollableFrame(
            popup,
            fg_color="#2b2b2b",
            corner_radius=10
        )
        container.pack(padx=20, pady=(0, 10), fill="both", expand=True)
        container.parent_canvas.yview_moveto(0)

        try:
            docx_file = Document(file_path)
            # Show paragraphs
            for para in docx_file.paragraphs:

                if para.text.strip():
                    text_label = ctk.CTkLabel(
                        container,
                        text=para.text,
                        text_color="white",
                        font=("Arial", 14),
                        wraplength=480,
                        justify="left",
                        anchor="w"
                    )
                    text_label.pack(anchor="w", fill="x", padx=10, pady=(0, 5))

                    # Show Images
                    for rel in docx_file.part.rels.values():

                        if "image" in rel.target_ref:
                            image_data = rel.target_part.blob

                            docx_img = Image.open(BytesIO(image_data))

                            docx_preview = ctk.CTkImage(
                                light_image=docx_img,
                                size=(320, 220)
                            )

                            img_label = ctk.CTkLabel(
                                container,
                                text="",
                                image=docx_preview
                            )
                            img_label.pack(pady=10)
                            img_label.image = docx_preview

        except Exception:
            error_label = ctk.CTkLabel(
                container,
                text="Error reading DOCX file.",
                text_color="gray"
            )
            error_label.pack(pady=20)

        ok_btn = ctk.CTkButton(
            popup,
            text="OK",
            width=120,
            height=42,
            fg_color="#D4AF37",
            hover_color="#B8962E",
            text_color="black",
            command=popup.destroy
        )
        ok_btn.pack(pady=15)
        popup.bind("<Return>", lambda event: ok_btn.invoke())

    else:
        label = ctk.CTkLabel(
            popup,
            text="Preview not available for this file type.",
            text_color="gray"
        )
        label.pack(pady=50)

    popup.update_idletasks()

    root = parent.winfo_toplevel()

    parent_x = root.winfo_rootx()
    parent_y = root.winfo_rooty()

    parent_width = root.winfo_width()
    parent_height = root.winfo_height()

    popup_width = popup.winfo_width()
    popup_height = popup.winfo_height()

    x = parent_x + (parent_width // 2) - (popup_width // 2) - 252
    y = parent_y + (parent_height // 2) - (popup_height // 2) - 409

    popup.geometry(f"+{x}+{y}")
