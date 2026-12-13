
import logging
import os
import smtplib
from pathlib import Path
from email.message import EmailMessage

from dotenv import load_dotenv

# Load .env from the backend directory
ENV_PATH = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(ENV_PATH)

logger = logging.getLogger(__name__)

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465


def send_research_report(
    recipient: str,
    subject: str,
    report_content: str,
) -> dict:

    if not recipient or not recipient.strip():
        raise ValueError("Recipient email cannot be empty.")

    if not report_content or not report_content.strip():
        raise ValueError("Report content cannot be empty.")

    sender_email = os.getenv("GMAIL_ADDRESS")
    app_password = os.getenv("GMAIL_APP_PASSWORD")

    if not sender_email or not app_password:
        raise RuntimeError("Gmail credentials are missing.")

    message = EmailMessage()
    message["From"] = sender_email
    message["To"] = recipient.strip()
    message["Subject"] = subject

    message.set_content(report_content)

    try:
        with smtplib.SMTP_SSL(
            SMTP_SERVER,
            SMTP_PORT,
            timeout=30,
        ) as server:

            server.login(
                sender_email,
                app_password.replace(" ", ""),
            )

            server.send_message(message)

        logger.info(
            "Research report successfully sent to %s",
            recipient,
        )

        return {
            "status": "success",
            "recipient": recipient,
            "message": "Research report sent successfully.",
        }

    except (smtplib.SMTPException, OSError):
        logger.exception("Gmail delivery failed.")
        raise
