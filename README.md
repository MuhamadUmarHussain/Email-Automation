# Email Automation

A Python script to send emails in batches using Gmail SMTP, with support for one or multiple sender accounts.

The app reads:
- recipients from `data/emails.txt`
- subject lines from `data/subjects.txt`
- message templates from `data/messages.txt`
- already-sent recipients from `data/sent_log.txt`

## Features

- Batch sending with delays between emails and batches
- Random subject + message selection per email
- Retry support for failed sends
- Skip already-sent recipients using `data/sent_log.txt`
- Menu to send from:
  - a single account
  - all configured accounts (round-robin distribution)

## Requirements

- Python 3.10+
- A Gmail account with an App Password

## 1) Install dependencies

From the project root:

```bash
pip install -r requirements.txt
```

## 2) Configure environment variables

Create or edit `.env` in the project root.

### Option A: Single account

```env
EMAIL=youraddress@gmail.com
APP_PASSWORD=your_16_char_gmail_app_password
```

### Option B: Multiple accounts (recommended for higher volume)

```env
EMAIL_1=first@gmail.com
APP_PASSWORD_1=first_account_app_password

EMAIL_2=second@gmail.com
APP_PASSWORD_2=second_account_app_password
```

Notes:
- App passwords can be pasted with or without spaces.
- The script checks numbered variables first (`EMAIL_1`, `APP_PASSWORD_1`, etc.).
- If numbered variables are not found, it falls back to single `EMAIL`/`APP_PASSWORD`.

## 3) Prepare data files

### `data/emails.txt`
One recipient per line:

```text
person1@example.com
person2@example.com
```

### `data/subjects.txt`
One subject per line:

```text
Quick question
Following up
Hello from our team
```

### `data/messages.txt`
Messages are split by `---` and can be multi-line:

```text
Hi there,
This is message template #1.
---
Hello,
This is message template #2.
Best regards,
Your Name
```

### `data/sent_log.txt`
- Optional file.
- Auto-created/updated by the script.
- Contains recipients that were already sent to (one email per line).

## 4) Run the program

From the project root:

```bash
python main.py
```

You will see a menu:
- Select a specific sender account, or
- Choose the option to divide emails across all accounts.

## Configuration defaults

These are defined in `config.py`:
- `BATCH_SIZE = 5`
- `DELAY_BETWEEN_BATCH = 10` seconds
- `DELAY_BETWEEN_EMAILS = 2` seconds

Adjust these values in `config.py` if needed.

## Troubleshooting

- "Missing sender credentials"
  - Check `.env` keys and values.
- "No subjects found in data/subjects.txt"
  - Add at least one non-empty subject line.
- "No messages found in data/messages.txt"
  - Add at least one message block.
- Emails not sending
  - Verify Gmail App Password is valid.
  - Ensure SMTP access is not blocked by account security settings.

## Important note

Use this script responsibly and only with recipients who have consented to receive your emails.
