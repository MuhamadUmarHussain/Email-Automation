import smtplib
import time
from email.message import EmailMessage

from config import APP_PASSWORD, EMAIL, SMTP_PORT, SMTP_SERVER


def connect_smtp() -> smtplib.SMTP_SSL:
	server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT)
	server.login(EMAIL, APP_PASSWORD)
	return server


def send_email(
	to_email: str,
	subject: str,
	message: str,
	max_retries: int = 0,
	retry_delay: int = 2,
) -> bool:
	email_message = EmailMessage()
	email_message["From"] = EMAIL
	email_message["To"] = to_email
	email_message["Subject"] = subject
	email_message.set_content(message)

	attempts = max_retries + 1
	for attempt in range(1, attempts + 1):
		try:
			with connect_smtp() as server:
				server.send_message(email_message)
			return True
		except (smtplib.SMTPException, OSError) as error:
			if attempt == attempts:
				print(f"Failed to send email to {to_email}: {error}")
				return False

			time.sleep(retry_delay)

	return False
