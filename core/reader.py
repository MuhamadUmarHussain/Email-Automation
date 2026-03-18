from pathlib import Path
import random


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

EMAILS_FILE = DATA_DIR / "emails.txt"
SUBJECTS_FILE = DATA_DIR / "subjects.txt"
MESSAGES_FILE = DATA_DIR / "messages.txt"


def _read_lines(file_path: Path) -> list[str]:
	with file_path.open("r", encoding="utf-8") as file:
		return [line.strip() for line in file.readlines() if line.strip()]


def read_emails() -> list[str]:
	return _read_lines(EMAILS_FILE)


def read_subjects() -> list[str]:
	return _read_lines(SUBJECTS_FILE)


def read_messages() -> list[str]:
	with MESSAGES_FILE.open("r", encoding="utf-8") as file:
		content = file.read()

	# Messages are separated by --- and can contain multiple lines.
	return [part.strip() for part in content.split("---") if part.strip()]


def get_random_email() -> str:
	emails = read_emails()
	if not emails:
		raise ValueError("No emails found in data/emails.txt")
	return random.choice(emails)


def get_random_subject() -> str:
	subjects = read_subjects()
	if not subjects:
		raise ValueError("No subjects found in data/subjects.txt")
	return random.choice(subjects)


def get_random_message() -> str:
	messages = read_messages()
	if not messages:
		raise ValueError("No messages found in data/messages.txt")
	return random.choice(messages)


def get_random_content() -> tuple[str, str, str]:
	return get_random_email(), get_random_subject(), get_random_message()
