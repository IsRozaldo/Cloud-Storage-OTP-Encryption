import customtkinter as ctk
from PIL import Image
import os
from gui.components.storage import show_storage, show_single_file
from gui.components.upload_files import show_upload
from gui.components.logout import logout
from gui.components.recent_downloads import show_recent_downloads
from security.encryption import show_encrypted_files
from storage.security_logs import get_security_logs
from security.settings import show_settings


class DashboardWindow(ctk.CTk):

    def __init__(self, username_logged, stored_hash):
        super().__init__()

        self.username_logged = username_logged
        self.stored_hash = stored_hash

        self.title("CloudSecure Dashboard")
        # Full Screen
        self.after(100, lambda: self.state("zoomed"))

        # Sidebar
        self.sidebar = ctk.CTkFrame(self, width=250, corner_radius=0, fg_color="#050303")
        self.sidebar.pack(side="left", fill="y")

        # Logo
        logo = ctk.CTkImage(
            light_image=Image.open("assets/cloudsecure logo.png"),
            size=(200, 125)
        )

        self.logo = ctk.CTkLabel(
            self.sidebar,
            text="",
            image=logo
        )
        self.logo.pack(pady=20)

        # Icons
        self.icon_storage = ctk.CTkImage(Image.open("assets/icons/storage icon.png"), size=(20, 20))
        self.icon_upload = ctk.CTkImage(Image.open("assets/icons/upload icon.png"), size=(20, 20))
        self.icon_lock = ctk.CTkImage(Image.open("assets/icons/encrypt icon.png"), size=(20, 20))
        self.icon_download = ctk.CTkImage(Image.open("assets/icons/download icon.png"), size=(20, 20))
        self.icon_logs = ctk.CTkImage(Image.open("assets/icons/logs icon.png"), size=(20, 20))
        self.icon_settings = ctk.CTkImage(Image.open("assets/icons/settings icon.png"), size=(20, 20))
        self.icon_logout = ctk.CTkImage(Image.open("assets/icons/logout icon.png"), size=(20, 20))

        # Buttons
        buttons = [
            ("My Storage", self.icon_storage, lambda: show_storage(self.content_frame, username_logged)),
            ("Upload Files", self.icon_upload, lambda: show_upload(self.content_frame)),
            ("Encrypted Files", self.icon_lock, lambda: show_encrypted_files(self.content_frame, self.username_logged)),
            ("Recent Downloads", self.icon_download, lambda: show_recent_downloads(self.content_frame, self.username_logged)),
            ("Security Logs", self.icon_logs, lambda: self.show_security_logs(self.content_frame, self.username_logged))
        ]

        self.sidebar_buttons = []
        self.active_button = None

        for name, icon, command in buttons:
            btn = ctk.CTkButton(
                self.sidebar,
                text=name,
                image=icon,
                compound="left",
                width=165,
                height=35,
                fg_color="transparent",
                hover_color="#947922",
                text_color="white",
                anchor="w"
            )
            btn.configure(
                command=lambda b=btn, cmd=command: self.activate_sidebar_button(b, cmd)
            )
            btn.pack(pady=7, padx=20)

            self.sidebar_buttons.append(btn)

        # Button Spacers
        self.sidebar_spacer = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        self.sidebar_spacer.pack(fill="both", expand=True)

        # Settings Button
        self.setting_button = ctk.CTkButton(
            self.sidebar,
            text="Settings",
            image=self.icon_settings,
            compound="left",
            anchor="w",
            width=165,
            height=35,
            fg_color="transparent",
            hover_color="#947922",
            text_color="white",
            command=lambda: show_settings(
                self.content_frame,
                self.username_logged
            )
        )
        self.setting_button.pack(pady=7, padx=20, fill="x")

        # Logout Button
        self.logout_button = ctk.CTkButton(
            self.sidebar,
            text="Log Out",
            image=self.icon_logout,
            compound="left",
            anchor="w",
            width=165,
            height=35,
            fg_color="transparent",
            hover_color="#947922",
            text_color="white",
            command=lambda: logout(self)
        )
        self.logout_button.pack(pady=7, padx=20, fill="x")

        # Main Area
        self.main_area = ctk.CTkFrame(self, fg_color="#e8e7e6")
        self.main_area.pack(side="left", fill="both", expand=True)

        # Top Bar
        self.top_bar = ctk.CTkFrame(self.main_area, height=50, fg_color="transparent")
        self.top_bar.pack(fill="x", pady=20, padx=20)

        # Left Frame (Search Function)
        left_frame = ctk.CTkFrame(self.top_bar, fg_color="transparent")
        left_frame.pack(side="left", fill="x", expand=True)

        self.search_bar = ctk.CTkEntry(
            left_frame,
            placeholder_text="Search files...",
            font=("Arial", 14),
            width=225,
            height=35,
            fg_color="#ffffff",
            text_color="black"
        )
        self.search_bar.pack(side="left", padx=(0, 10))
        self.search_bar.bind("<KeyRelease>", self.update_search_results)

        self.search_results = ctk.CTkFrame(
            self,
            fg_color="#000000",
            corner_radius=12,
            width=225,
            height=10
        )

        # Center Frame (Dashboard Title)
        center_frame = ctk.CTkFrame(self.top_bar, fg_color="transparent")
        center_frame.pack(side="left", fill="x", expand=True)

        label = ctk.CTkLabel(
            center_frame,
            text="Welcome to the dashboard",
            font=("Arial", 30),
            text_color="black",
            width=850
        )
        label.pack(anchor="center")

        # Right Frane (Username)
        right_frame = ctk.CTkFrame(self.top_bar, fg_color="transparent")
        right_frame.pack(side="right")

        user_label = ctk.CTkLabel(
            right_frame,
            text=f"Logged in as: {self.username_logged}",
            font=("Arial", 16),
            text_color="black",
            width=450
        )
        user_label.pack()

        # Content Frame
        self.content_frame = ctk.CTkFrame(self.main_area, fg_color="#ffffff")
        self.content_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        # Load default page
        show_storage(self.content_frame, username_logged)

    def update_search_results(self, username):

        query = self.search_bar.get().lower().strip()

        for widget in self.search_results.winfo_children():
            widget.destroy()

        if not query:
            self.search_results.place_forget()
            return

        files = os.listdir("uploads")

        matches = [f for f in files if query in f.lower()]

        if not matches:
            self.search_results.place_forget()
            return

        for file in matches:
            btn = ctk.CTkButton(
                self.search_results,
                text=file,
                anchor="w",
                width=205,
                height=34,
                corner_radius=8,
                fg_color="transparent",
                hover_color="#D4AF37",
                text_color="white",
                command=lambda f=file: self.open_selected_result(f, username)
            )
            btn.pack(padx=8, pady=4, fill="x")

        dropdown_height = min(len(matches) * 42, 170)

        self.search_results.configure(
            width=225,
            height=dropdown_height
        )

        self.search_results.place(
            x=(self.search_bar.winfo_rootx() - self.winfo_rootx()) - 55,
            y=(self.search_bar.winfo_rooty() - self.winfo_rooty()) + 30
        )

    def open_selected_result(self, filename, username):

        show_single_file(self.content_frame, filename, username)

        self.search_results.place_forget()
        self.search_bar.delete(0, "end")

    def activate_sidebar_button(self, clicked_button, page_command):

        # Reset Button
        for btn in self.sidebar_buttons:
            btn.configure(
                fg_color="transparent",
                text_color="white"
            )

        # Highlight Active Button
        clicked_button.configure(
            fg_color="#D4AF37",
            text_color="black"
        )
        self.active_button = clicked_button

        # Open Page
        if page_command:
            page_command()

    def show_security_logs(self, content_frame, username):
        for widget in content_frame.winfo_children():
            widget.destroy()

        title = ctk.CTkLabel(
            content_frame,
            text="Security Logs",
            font=("Arial", 28, "bold"),
            text_color="black"
        )
        title.pack(pady=20)

        logs = get_security_logs(username)

        if not logs:
            empty = ctk.CTkLabel(
                content_frame,
                text="No security logs yet.",
                text_color="gray"
            )
            empty.pack(pady=40)
            return

        scroll_frame = ctk.CTkScrollableFrame(
            content_frame,
            fg_color="transparent",
            width=900,
            height=500
        )
        scroll_frame.pack(fill="both", expand=True, padx=30, pady=(0, 20))

        for action, timestamp in logs:
            row = ctk.CTkFrame(
                scroll_frame,
                fg_color="#f4f4f4",
                corner_radius=12,
                height=60
            )
            row.pack(fill="x", pady=8)
            row.pack_propagate(False)

            action_label = ctk.CTkLabel(
                row,
                text=action,
                font=("Arial", 15, "bold"),
                text_color="black"
            )
            action_label.pack(anchor="w", padx=20, pady=(10, 0))

            time_label = ctk.CTkLabel(
                row,
                text=timestamp,
                font=("Arial", 12),
                text_color="gray"
            )
            time_label.pack(anchor="w", padx=20, pady=(0, 8))
