import os
import sys
from dotenv import load_dotenv

load_dotenv()

BEEHIIV_API_KEY = os.getenv("BEEHIIV_API_KEY")
BEEHIIV_PUBLICATION_ID = os.getenv("BEEHIIV_PUBLICATION_ID")
STRIPE_API_KEY = os.getenv("STRIPE_API_KEY")
GOOGLE_SHEETS_CREDENTIALS_FILE = os.getenv("GOOGLE_SHEETS_CREDENTIALS_FILE", "service_account.json")
GOOGLE_SHEET_ID = os.getenv("GOOGLE_SHEET_ID")

REQUIRED = {
    "BEEHIIV_API_KEY": BEEHIIV_API_KEY,
    "BEEHIIV_PUBLICATION_ID": BEEHIIV_PUBLICATION_ID,
    "STRIPE_API_KEY": STRIPE_API_KEY,
    "GOOGLE_SHEET_ID": GOOGLE_SHEET_ID,
}


def validate():
    missing = [name for name, value in REQUIRED.items() if not value]
    if missing:
        print(f"Missing required environment variables: {', '.join(missing)}")
        print("Copy .env.example to .env and fill in the values.")
        sys.exit(1)

    if not os.path.exists(GOOGLE_SHEETS_CREDENTIALS_FILE):
        print(f"Google service account credentials file not found: {GOOGLE_SHEETS_CREDENTIALS_FILE}")
        print("Download it from Google Cloud Console and place it in the project root.")
        sys.exit(1)
