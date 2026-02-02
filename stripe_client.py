import stripe
import config


def _init():
    stripe.api_key = config.STRIPE_API_KEY


def get_payment_history(stripe_customer_ids):
    """Fetch payment history (charges/invoices) for a list of Stripe customer IDs."""
    _init()
    all_payments = []

    for i, customer_id in enumerate(stripe_customer_ids):
        if (i + 1) % 10 == 0:
            print(f"  Fetching payments for customer {i + 1}/{len(stripe_customer_ids)}...")

        try:
            invoices = stripe.Invoice.list(customer=customer_id, limit=100)
            for inv in invoices.auto_paging_iter():
                all_payments.append({
                    "stripe_customer_id": customer_id,
                    "invoice_id": inv.id,
                    "amount": inv.amount_paid / 100,  # cents to dollars
                    "currency": (inv.currency or "usd").upper(),
                    "status": inv.status,
                    "description": inv.get("description") or _invoice_line_description(inv),
                    "invoice_date": inv.created,
                    "period_start": inv.period_start,
                    "period_end": inv.period_end,
                    "invoice_url": inv.hosted_invoice_url,
                })
        except stripe.error.StripeError as e:
            print(f"  Warning: Could not fetch invoices for {customer_id}: {e}")

    print(f"Fetched {len(all_payments)} total payment records")
    return all_payments


def _invoice_line_description(invoice):
    """Extract description from invoice line items."""
    lines = invoice.get("lines", {}).get("data", [])
    if lines:
        return lines[0].get("description", "")
    return ""
