import smtplib
import ssl
from email.message import EmailMessage
EMAIL_ADDRESS = "aryanmalav123@gmail.com"
APP_PASSWORD = ""
RECEIVER_ADDRESS = "aryanmalav123@gmail.com"

msg = EmailMessage()
msg["From"] = EMAIL_ADDRESS
msg["To"] = RECEIVER_ADDRESS
msg["Subject"] = "HELLO FOR PYTHON......"

msg.set_content("THIS EMAIL WAS SHARED to receive the email")
context = ssl.create_default_context()

with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
    server.login(EMAIL_ADDRESS, APP_PASSWORD,)
    server.send_message(msg)


