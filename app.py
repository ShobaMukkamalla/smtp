import smtplib
import os
from dotenv import load_dotenv
load_dotenv()
EMAIL_HOST = os.getenv("EMAIL_HOST")
EMAIL_PORT = int(os.getenv("EMAIL_PORT"))
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
recipients = [
    
    "santhiravuri1@gmail.com",
     "gowrireddy352@gmail.com",
     "mukkamallashoba@gmail.com",
]
message = """subject: Python Training Notification
Hello,

This is your friend shoba

frnd, ur a best person to me.
Please do not reply to this email.
If you want to reply, send 1000 rupees 

Regards,
shoba


"""

server = smtplib.SMTP(EMAIL_HOST, EMAIL_PORT)
server.starttls()
server.login(EMAIL_USER, EMAIL_PASSWORD)

for receiver in recipients:
    server.sendmail(
        EMAIL_USER,
        receiver,
        message
    )
    print(f"Email sent successfully to {receiver}")
server.quit()
