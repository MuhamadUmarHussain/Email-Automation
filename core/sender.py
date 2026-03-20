import smtplib
import time
from email.message import EmailMessage

from config import APP_PASSWORD, EMAIL, SMTP_PORT, SMTP_SERVER


def connect_smtp(from_email: str, app_password: str) -> smtplib.SMTP_SSL:
	server = smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT)
	server.login(from_email, app_password)
	return server


def send_email(
	to_email: str,
	subject: str,
	message: str,
	from_email: str = "",
	app_password: str = "",
	max_retries: int = 0,
	retry_delay: int = 2,
) -> bool:
	active_email = (from_email or EMAIL).strip()
	active_password = (app_password or APP_PASSWORD).replace(" ", "").strip()

	if not active_email or not active_password:
		print("Missing sender credentials. Check your .env configuration.")
		return False

	email_message = EmailMessage()
	email_message["From"] = active_email
	email_message["To"] = to_email
	email_message["Subject"] = subject
	email_message.set_content(message)

	attempts = max_retries + 1
	for attempt in range(1, attempts + 1):
		try:
			with connect_smtp(active_email, active_password) as server:
				server.send_message(email_message)
			return True
		except (smtplib.SMTPException, OSError) as error:
			if attempt == attempts:
				print(f"Failed to send email to {to_email}: {error}")
				return False

			time.sleep(retry_delay)

	return False
