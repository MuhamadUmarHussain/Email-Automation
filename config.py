import os
from pathlib import Path

from dotenv import load_dotenv


load_dotenv()

EMAIL = os.getenv("EMAIL", "")
APP_PASSWORD = os.getenv("APP_PASSWORD", "")

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465

BATCH_SIZE = 5        # emails per batch
DELAY_BETWEEN_BATCH = 30  # seconds
DELAY_BETWEEN_EMAILS = 10  # seconds


def _normalize_password(password: str) -> str:
	# Gmail app passwords are often copied with spaces for readability.
	return password.replace(" ", "").strip()


def _parse_accounts_from_env_file(env_path: Path) -> list[dict[str, str]]:
	if not env_path.exists():
		return []

	accounts: list[dict[str, str]] = []
	current_email = ""
	current_password = ""

	with env_path.open("r", encoding="utf-8") as file:
		for raw_line in file:
			line = raw_line.strip()
			if not line:
				continue

			# Support commented entries like: # EMAIL=... and # APP_PASSWORD=...
			if line.startswith("#"):
				line = line.lstrip("#").strip()

			if line.startswith("EMAIL="):
				current_email = line.split("=", 1)[1].strip()
			elif line.startswith("APP_PASSWORD="):
				current_password = line.split("=", 1)[1].strip()

			if current_email and current_password:
				accounts.append(
					{
						"email": current_email,
						"app_password": _normalize_password(current_password),
					}
				)
				current_email = ""
				current_password = ""

	return accounts


def get_email_accounts() -> list[dict[str, str]]:
	"""
	Returns all configured sender accounts.

	Priority:
	1) Numbered environment variables: EMAIL_1/APP_PASSWORD_1, EMAIL_2/APP_PASSWORD_2, ...
	2) Repeated EMAIL/APP_PASSWORD entries in .env (including commented lines)
	3) Single EMAIL/APP_PASSWORD from environment
	"""
	accounts: list[dict[str, str]] = []

	# 1) Numbered environment variables
	for index in range(1, 51):
		email = os.getenv(f"EMAIL_{index}", "").strip()
		password = os.getenv(f"APP_PASSWORD_{index}", "").strip()
		if email and password:
			accounts.append(
				{
					"email": email,
					"app_password": _normalize_password(password),
				}
			)

	if accounts:
		return accounts

	# 2) Parse .env directly to support repeated keys in account blocks
	env_accounts = _parse_accounts_from_env_file(Path(__file__).resolve().parent / ".env")
	if env_accounts:
		return env_accounts

	# 3) Fallback to single account values
	if EMAIL and APP_PASSWORD:
		return [{"email": EMAIL, "app_password": _normalize_password(APP_PASSWORD)}]

	return []