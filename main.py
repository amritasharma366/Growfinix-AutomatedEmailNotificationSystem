import os
import smtplib

from dotenv import load_dotenv

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Load environment variables from the .env file
load_dotenv()

# Read email credentials
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")


def read_email_list(file_name):
    """
    Reads recipient emails and names from a text file.
    Format:
    email@example.com,Name
    """
    recipients = []

    try:
        with open(file_name, "r") as file:
            for line in file:
                if line.strip():  # Ignore empty lines
                    email, name = line.strip().split(",")
                    recipients.append((email.strip(), name.strip()))
    except FileNotFoundError:
        print(f"Error: '{file_name}' not found.")
    except ValueError:
        print("Error: Check the format of emails.txt. It should be:")
        print("email@example.com,Name")

    return recipients


def send_email(receiver_email, receiver_name):
    """
    Sends a personalized confirmation email.
    """

    subject = "Confirmation Email"

    body = f"""Hello {receiver_name},

This is a personalized confirmation email sent automatically using Python.

Your registration/order has been successfully confirmed.

Thank you for choosing our service!

Best Regards,
Automation Email Notification System
"""

    # Create email
    message = MIMEMultipart()
    message["From"] = EMAIL_USER
    message["To"] = receiver_email
    message["Subject"] = subject

    message.attach(MIMEText(body, "plain"))

    try:
        # Connect to Gmail SMTP Server
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()

        # Login
        server.login(EMAIL_USER, EMAIL_PASS)

        # Send Email
        server.send_message(message)

        print(f"✔ Email successfully sent to {receiver_name} ({receiver_email})")

        server.quit()

    except Exception as e:
        print(f"❌ Failed to send email to {receiver_email}")
        print("Reason:", e)


def main():
    recipients = read_email_list("emails.txt")

    if not recipients:
        print("No recipients found.")
        return

    print("\nSending Emails...\n")

    for email, name in recipients:
        send_email(email, name)

    print("\nAll emails processed.")


if __name__ == "__main__":
    main()