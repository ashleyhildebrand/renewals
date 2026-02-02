import requests
import config


BASE_URL = "https://api.beehiiv.com/v2"


def _headers():
    return {
        "Authorization": f"Bearer {config.BEEHIIV_API_KEY}",
        "Content-Type": "application/json",
    }


def get_premium_subscribers():
    """Fetch all subscribers with premium tier and Stripe customer ID info."""
    url = f"{BASE_URL}/publications/{config.BEEHIIV_PUBLICATION_ID}/subscriptions"
    params = {
        "limit": 100,
        "expand[]": "subscription_premium_tiers",
        "status": "active",
    }

    subscribers = []
    cursor = None

    while True:
        if cursor:
            params["cursor"] = cursor

        resp = requests.get(url, headers=_headers(), params=params)
        resp.raise_for_status()
        data = resp.json()

        for sub in data.get("data", []):
            stripe_id = sub.get("stripe_customer_id")
            if not stripe_id:
                continue

            tiers = sub.get("subscription_premium_tiers", [])
            tier_names = [t.get("tier_name", "Unknown") for t in tiers] if tiers else ["N/A"]

            subscribers.append({
                "email": sub.get("email"),
                "stripe_customer_id": stripe_id,
                "status": sub.get("status"),
                "created_at": sub.get("created"),
                "premium_tiers": ", ".join(tier_names),
            })

        cursor = data.get("next_cursor")
        if not cursor:
            break

    print(f"Found {len(subscribers)} premium subscribers with Stripe IDs")
    return subscribers
