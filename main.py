import random
import time

from config import (
	BATCH_SIZE,
	DELAY_BETWEEN_BATCH,
	DELAY_BETWEEN_EMAILS,
	get_email_accounts,
)
from core.reader import read_emails, read_messages, read_subjects
from core.sender import send_email
from core.utils import log_sent_email, read_sent_emails


def _get_pending_emails() -> list[str]:
	all_emails = read_emails()
	sent_emails = read_sent_emails()
	return [email for email in all_emails if email not in sent_emails]


def _send_with_one_account(
	pending_emails: list[str],
	account: dict[str, str],
	subjects: list[str],
	messages: list[str],
) -> tuple[int, int]:
	sent_count = 0
	failed_count = 0
	from_email = account["email"]
	app_password = account["app_password"]

	for i in range(0, len(pending_emails), BATCH_SIZE):
		batch = pending_emails[i : i + BATCH_SIZE]
		batch_number = (i // BATCH_SIZE) + 1
		print(f"Processing batch {batch_number}: {len(batch)} email(s)")

		for email in batch:
			subject = random.choice(subjects)
			message = random.choice(messages)
			success = send_email(
				email,
				subject,
				message,
				from_email=from_email,
				app_password=app_password,
				max_retries=1,
				retry_delay=2,
			)

			if success:
				log_sent_email(email)
				sent_count += 1
				print(f"Sent: {email}")
			else:
				failed_count += 1
				print(f"Skipped (failed): {email}")

			time.sleep(DELAY_BETWEEN_EMAILS)

		if i + BATCH_SIZE < len(pending_emails):
			print(f"Sleeping {DELAY_BETWEEN_BATCH}s before next batch...")
			time.sleep(DELAY_BETWEEN_BATCH)

	return sent_count, failed_count


def _send_divided_across_accounts(
	pending_emails: list[str],
	accounts: list[dict[str, str]],
	subjects: list[str],
	messages: list[str],
) -> tuple[int, int]:
	# Distribute emails in round-robin so all accounts are used fairly.
	distribution: dict[int, list[str]] = {index: [] for index in range(len(accounts))}
	for idx, email in enumerate(pending_emails):
		distribution[idx % len(accounts)].append(email)

	total_sent = 0
	total_failed = 0

	for index, account in enumerate(accounts):
		chunk = distribution[index]
		if not chunk:
			continue

		print(f"\nSending {len(chunk)} email(s) from \"{account['email']}\"")
		sent_count, failed_count = _send_with_one_account(chunk, account, subjects, messages)
		total_sent += sent_count
		total_failed += failed_count

	return total_sent, total_failed


def _print_menu(accounts: list[dict[str, str]], total_pending: int) -> None:
	print(f"\nTotal no of Emails: {total_pending}")
	for index, account in enumerate(accounts, start=1):
		print(f'{index}. Send Emails From "{account["email"]}"')
	print(f"{len(accounts) + 1}. Divide Emails on Accounts and Send From ALL")
	print("0. END PROGRAM")


def run_email_automation() -> None:
	accounts = get_email_accounts()
	if not accounts:
		print("No sender accounts found. Configure EMAIL_1/APP_PASSWORD_1 or update .env account blocks.")
		return

	subjects = read_subjects()
	messages = read_messages()

	if not subjects:
		raise ValueError("No subjects found in data/subjects.txt")
	if not messages:
		raise ValueError("No messages found in data/messages.txt")

	while True:
		pending_emails = _get_pending_emails()
		total_pending = len(pending_emails)

		if not pending_emails:
			print("No unsent emails found. Nothing to do.")
			return

		_print_menu(accounts, total_pending)
		choice = input("Choose option: ").strip()

		if choice == "0":
			print("Program ended.")
			return

		if choice.isdigit():
			selected = int(choice)
			if 1 <= selected <= len(accounts):
				account = accounts[selected - 1]
				print(f'\nSending emails from "{account["email"]}"')
				sent_count, failed_count = _send_with_one_account(
					pending_emails,
					account,
					subjects,
					messages,
				)
				print("\nRun summary:")
				print(f"Total attempted: {total_pending}")
				print(f"Sent: {sent_count}")
				print(f"Failed: {failed_count}")
				continue

			if selected == len(accounts) + 1:
				print("\nDividing emails across all configured accounts...")
				sent_count, failed_count = _send_divided_across_accounts(
					pending_emails,
					accounts,
					subjects,
					messages,
				)
				print("\nRun summary:")
				print(f"Total attempted: {total_pending}")
				print(f"Sent: {sent_count}")
				print(f"Failed: {failed_count}")
				continue

		print("Invalid option. Please choose a valid menu number.")


if __name__ == "__main__":
	run_email_automation()
