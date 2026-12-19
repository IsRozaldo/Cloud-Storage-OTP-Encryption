import smtplib
from email.mime.text import MIMEText
from tkinter import messagebox


def send_otp_email(receiver_email, otp):

    sender_email = "securecloudstorage01@gmail.com"
    app_password = "ftbr eqto agyh qrqw"

    subject = "Your SecureCloud OTP Code"
    body = f"Your verification code is: {otp}"

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver_email

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, app_password)
            server.send_message(msg)

        messagebox.showinfo("Email Verified", "Email sent successfully!")

    except Exception as e:
        messagebox.showerror("Invalid Email", "Email is incorrect", e)
