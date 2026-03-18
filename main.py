import random
import time

from config import BATCH_SIZE, DELAY_BETWEEN_BATCH, DELAY_BETWEEN_EMAILS
from core.reader import read_emails, read_messages, read_subjects
from core.sender import send_email
from core.utils import log_sent_email, read_sent_emails


def run_email_automation() -> None:
	# 1. Load all emails
	all_emails = read_emails()

	# 2. Load sent_log
	sent_emails = read_sent_emails()

	# 3. Remove already sent emails
	pending_emails = [email for email in all_emails if email not in sent_emails]

	if not pending_emails:
		print("No unsent emails found. Nothing to do.")
		return

	subjects = read_subjects()
	messages = read_messages()

	if not subjects:
		raise ValueError("No subjects found in data/subjects.txt")
	if not messages:
		raise ValueError("No messages found in data/messages.txt")

	total_pending = len(pending_emails)
	sent_count = 0
	failed_count = 0
	print(f"Starting send process for {total_pending} email(s).")

	# 4. LOOP in batches
	for i in range(0, len(pending_emails), BATCH_SIZE):
		batch = pending_emails[i : i + BATCH_SIZE]
		batch_number = (i // BATCH_SIZE) + 1
		print(f"Processing batch {batch_number}: {len(batch)} email(s)")

		# -> For each email
		for email in batch:
			# - Pick random subject
			subject = random.choice(subjects)

			# - Pick random message
			message = random.choice(messages)

			# - Send email
			success = send_email(email, subject, message, max_retries=1, retry_delay=2)

			if success:
				# - Save to sent_log
				log_sent_email(email)
				sent_count += 1
				print(f"Sent: {email}")
			else:
				failed_count += 1
				print(f"Skipped (failed): {email}")

			# - Wait (small delay)
			time.sleep(DELAY_BETWEEN_EMAILS)

		# -> After batch: Sleep (long delay)
		print(f"Sleeping {DELAY_BETWEEN_BATCH}s before next batch...")
		time.sleep(DELAY_BETWEEN_BATCH)

	print("\nRun summary:")
	print(f"Total attempted: {total_pending}")
	print(f"Sent: {sent_count}")
	print(f"Failed: {failed_count}")


if __name__ == "__main__":
	run_email_automation()
