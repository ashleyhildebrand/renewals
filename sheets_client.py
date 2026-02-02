import gspread
from google.oauth2.service_account import Credentials
import config


SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

HEADERS = [
    "Email",
    "Stripe Customer ID",
    "Subscriber Status",
    "Subscriber Since",
    "Premium Tiers",
    "Invoice ID",
    "Amount",
    "Currency",
    "Payment Status",
    "Description",
    "Invoice Date",
    "Period Start",
    "Period End",
    "Invoice URL",
]


def _get_client():
    creds = Credentials.from_service_account_file(
        config.GOOGLE_SHEETS_CREDENTIALS_FILE, scopes=SCOPES
    )
    return gspread.authorize(creds)


def write_to_sheet(rows):
    """Write rows to the configured Google Sheet. Clears existing data first."""
    client = _get_client()
    sheet = client.open_by_key(config.GOOGLE_SHEET_ID).sheet1

    sheet.clear()
    sheet.update(range_name="A1", values=[HEADERS])

    if rows:
        sheet.update(range_name="A2", values=rows)

    # Bold the header row
    sheet.format("A1:N1", {"textFormat": {"bold": True}})

    # Auto-resize isn't available via gspread, but freeze the header
    sheet.freeze(rows=1)

    print(f"Wrote {len(rows)} rows to Google Sheet")
