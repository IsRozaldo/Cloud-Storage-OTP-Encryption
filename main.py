import customtkinter as ctk
from PIL import Image
from storage.database import create_tables
from gui.register_window import RegisterWindow
from gui.login_window import LoginWindow

create_tables()

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


def open_register(parent):
    RegisterWindow(parent)


def open_login(parent):
    LoginWindow(parent)


class MainApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("CloudSecure")

        width = 700
        height = 500

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        x = (screen_width // 2) - (width // 2) + 100
        y = (screen_height // 2) - (height // 2) - 10

        self.geometry(f"{width}x{height}+{x}+{y}")

        '#---Logo---#'
        logo_image = ctk.CTkImage(light_image=Image.open("assets/cloudsecure logo.png"),
                                  size=(285, 200))

        logo_label = ctk.CTkLabel(self, image=logo_image, text="")
        logo_label.pack(pady=15)

        '#---App Name---#'
        title = ctk.CTkLabel(self, text="Cloud Secure", font=("Arial", 34, "bold"))
        title.pack(pady=5)

        '#---Slogan---#'
        slogan = ctk.CTkLabel(self, text="Secure Your Files. Protect Your Privacy.", font=("Arial", 16))
        slogan.pack(pady=5)

        '#---Description---#'
        description = ctk.CTkLabel(self, text="CloudSecure is a secure desktop application designed to protect your files using modern encryption and authentication technologies.",
                                   font=("Arial", 12), wraplength=500, justify="center")
        description.pack(pady=20)

        '#---Register Now---#'
        register_frame = ctk.CTkFrame(self, fg_color="transparent")
        register_frame.pack(pady=10)

        label1 = ctk.CTkLabel(register_frame, text="Don't have an account?")
        label1.grid(row=0, column=0, padx=2)

        register_button = ctk.CTkButton(
            register_frame,
            text="Register",
            width=120,
            fg_color="#D4AF37",
            hover_color="#B8962E",
            text_color="black",
            command=lambda: open_register(self)
        )
        register_button.grid(row=0, column=1, padx=2)

        '#---Login Now---#'
        login_frame = ctk.CTkFrame(self, fg_color="transparent")
        login_frame.pack(pady=10)

        label2 = ctk.CTkLabel(login_frame, text="Already a user?")
        label2.grid(row=0, column=0, padx=2)

        login_button = ctk.CTkButton(
            login_frame,
            text="Login",
            width=120,
            fg_color="#D4AF37",
            hover_color="#B8962E",
            text_color="black",
            command=lambda: open_login(self)
        )
        login_button.grid(row=0, column=1, padx=2)


app = MainApp()
app.mainloop()
