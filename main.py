from fetch_email import get_unread_emails
from classify import classify_email
from reply import generate_reply
from send_email import send_email
import os
import re

def extract_email_address(from_header):
    match = re.search(r'<(.+?)>', from_header)
    return match.group(1) if match else from_header


print("===== Email AI Assistant =====")


email_user = input("Enter your Gmail address: ")
app_password = input("Enter your Gmail App Password: ")


print("\nFetching emails...\n")
emails = get_unread_emails(email_user, app_password)


if not emails:
    print("No unread emails found.")
else:
    for mail in emails:
        print("=======================")
        print(f"From: {mail['from']}")
        print(f"Subject: {mail['subject']}")
        print("-----------------------")


        full_text = mail['subject'] + "\n\n" + mail['body']


        print("Classifying...")
        category = classify_email(full_text)
        print("Category:", category)


        print("\nGenerating reply...")
        reply = generate_reply(full_text)
        print("\nSuggested reply:\n")
        print(reply)

        choice = input("\nSend this reply? (y/n): ").strip().lower()

        recipient = extract_email_address(mail["from"])

        if choice == "y":
            send_email(
                sender_email=email_user,
                app_password=app_password,
                recipient_email=recipient,
                subject=mail["subject"],
                body=reply
            )
        else:
            print("Reply not sent.")




    print("\nDone.")

    #clrqhaulzfzkpbzr