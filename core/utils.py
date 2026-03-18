from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
SENT_LOG_FILE = DATA_DIR / "sent_log.txt"


def read_sent_emails() -> set[str]:
	if not SENT_LOG_FILE.exists():
		return set()

	with SENT_LOG_FILE.open("r", encoding="utf-8") as file:
		return {line.strip() for line in file.readlines() if line.strip()}


def is_already_sent(email: str) -> bool:
	return email.strip() in read_sent_emails()


def filter_unsent_emails(emails: list[str]) -> list[str]:
	sent_emails = read_sent_emails()
	return [email for email in emails if email.strip() and email.strip() not in sent_emails]


def log_sent_email(email: str) -> None:
	email = email.strip()
	if not email:
		return

	if is_already_sent(email):
		return

	DATA_DIR.mkdir(parents=True, exist_ok=True)
	with SENT_LOG_FILE.open("a", encoding="utf-8") as file:
		file.write(f"{email}\n")
