import smtplib
from email.message import EmailMessage


def send_email(
    sender_email,
    app_password,
    recipient_email,
    subject,
    body
):
    msg = EmailMessage()
    msg["From"] = sender_email
    msg["To"] = recipient_email
    msg["Subject"] = "Re: " + subject
    msg.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, app_password)
        server.send_message(msg)

    print("Email sent successfully.")
