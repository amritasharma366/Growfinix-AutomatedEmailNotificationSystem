# Automated Email Notification System

## Project Title

Automated Email Notification System

---

## Objective

The objective of this project is to automate the process of sending personalized confirmation emails to multiple recipients using Python. The project also demonstrates secure handling of email credentials through environment variables.

---

## Problem Statement

Organizations often need to send confirmation emails to multiple users. Sending these emails manually is time-consuming and prone to errors. This project automates the process by reading recipient details from a file and sending emails automatically.

---

## Technologies Used

* Python
* smtplib
* email.mime
* python-dotenv

---

## Modules Used

### os

Used to access environment variables.

### smtplib

Used to establish an SMTP connection and send emails.

### dotenv

Loads sensitive credentials from the `.env` file.

### email.mime

Creates properly formatted email messages.

---

## Project Workflow

1. Load environment variables.
2. Read recipient information from `emails.txt`.
3. Create a personalized email message.
4. Connect to Gmail SMTP server.
5. Authenticate using Gmail App Password.
6. Send the email.
7. Display the result in the terminal.

---

## Project Structure

* `main.py` – Main application logic.
* `emails.txt` – Recipient email list.
* `.env` – Email credentials.
* `.gitignore` – Prevents sensitive files from being uploaded.
* `requirements.txt` – Project dependencies.
* `README.md` – GitHub documentation.
* `documentation/` – Project report.
* `screenshots/` – Execution screenshots.

---

## Results

The application successfully sends personalized confirmation emails to the specified recipients. The terminal displays the status of each email, confirming successful execution.

---

## Conclusion

The Automated Email Notification System demonstrates how Python can automate repetitive communication tasks efficiently. It also highlights the importance of secure credential management using environment variables and follows good software development practices suitable for real-world applications.
