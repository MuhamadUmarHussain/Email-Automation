import os

from dotenv import load_dotenv


load_dotenv()

EMAIL = os.getenv("EMAIL", "")
APP_PASSWORD = os.getenv("APP_PASSWORD", "")

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465

BATCH_SIZE = 5        # emails per batch
DELAY_BETWEEN_BATCH = 10  # seconds
DELAY_BETWEEN_EMAILS = 2  # seconds