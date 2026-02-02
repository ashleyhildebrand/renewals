from datetime import datetime, timezone

import config
from beehiiv_client import get_premium_subscribers
from stripe_client import get_payment_history
from sheets_client import write_to_sheet


def _format_timestamp(ts):
    """Convert a unix timestamp to a readable date string."""
    if not ts:
        return ""
    return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d")


def main():
    config.validate()

    # Step 1: Get premium subscribers from beehiiv
    print("Fetching premium subscribers from beehiiv...")
    subscribers = get_premium_subscribers()

    if not subscribers:
        print("No premium subscribers with Stripe IDs found. Nothing to sync.")
        return

    # Step 2: Get payment history from Stripe
    stripe_ids = [s["stripe_customer_id"] for s in subscribers]
    print(f"Fetching payment history from Stripe for {len(stripe_ids)} customers...")
    payments = get_payment_history(stripe_ids)

    # Build a lookup from stripe_customer_id -> subscriber info
    sub_lookup = {s["stripe_customer_id"]: s for s in subscribers}

    # Step 3: Combine into rows for the sheet
    rows = []
    for payment in payments:
        sub = sub_lookup.get(payment["stripe_customer_id"], {})
        rows.append([
            sub.get("email", ""),
            payment["stripe_customer_id"],
            sub.get("status", ""),
            _format_timestamp(sub.get("created_at")),
            sub.get("premium_tiers", ""),
            payment["invoice_id"],
            payment["amount"],
            payment["currency"],
            payment["status"],
            payment["description"],
            _format_timestamp(payment["invoice_date"]),
            _format_timestamp(payment["period_start"]),
            _format_timestamp(payment["period_end"]),
            payment["invoice_url"] or "",
        ])

    # Sort by email then invoice date
    rows.sort(key=lambda r: (r[0], r[10]))

    # Step 4: Write to Google Sheets
    print(f"Writing {len(rows)} rows to Google Sheets...")
    write_to_sheet(rows)

    print("Done!")


if __name__ == "__main__":
    main()
