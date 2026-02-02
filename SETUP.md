# Setup Guide

This script pulls subscriber payment history from beehiiv + Stripe and writes it to a Google Sheet. You need three sets of credentials.

---

## 1. beehiiv API Key

1. Log in to [beehiiv](https://app.beehiiv.com)
2. Go to **Settings → Integrations → API Keys**
3. Click **Create New API Key**
4. Give it a name (e.g. "renewals-script") and copy the key
5. Copy your **Publication ID** — it's in the URL when viewing your publication: `app.beehiiv.com/publications/pub_xxxxxxxx/...`

> Note: API access requires a beehiiv paid plan.

## 2. Stripe API Key (from your client)

Ask your client to create a **restricted API key** with read-only access. This is safer than sharing their full secret key.

**Tell your client:**

1. Go to [Stripe Dashboard → Developers → API Keys](https://dashboard.stripe.com/apikeys)
2. Click **Create restricted key**
3. Name it "renewals-export" (or similar)
4. Set these permissions to **Read** (everything else can be "None"):
   - **Customers** → Read
   - **Invoices** → Read
   - **Charges** → Read
5. Click **Create key** and send you the `rk_live_...` key

> The key will start with `rk_live_` (restricted key) or `sk_live_` (secret key). Either works.

## 3. Google Sheets Service Account

### Create the service account

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a new project (or select an existing one)
3. Go to **APIs & Services → Library**
4. Search for and enable both:
   - **Google Sheets API**
   - **Google Drive API**
5. Go to **APIs & Services → Credentials**
6. Click **Create Credentials → Service Account**
7. Give it a name (e.g. "renewals-sheets") and click **Done**
8. Click on the service account you just created
9. Go to the **Keys** tab → **Add Key → Create new key → JSON**
10. Save the downloaded file as `service_account.json` in this project folder

### Create and share the Google Sheet

1. Create a new Google Sheet at [sheets.google.com](https://sheets.google.com)
2. Copy the **Sheet ID** from the URL: `https://docs.google.com/spreadsheets/d/SHEET_ID_HERE/edit`
3. Open `service_account.json` and find the `client_email` field (looks like `name@project.iam.gserviceaccount.com`)
4. In your Google Sheet, click **Share** and add that email as an **Editor**

## 4. Configure the .env file

```bash
cp .env.example .env
```

Fill in all values:

```
BEEHIIV_API_KEY=your_key_here
BEEHIIV_PUBLICATION_ID=pub_xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
STRIPE_API_KEY=rk_live_xxxxxxxx
GOOGLE_SHEETS_CREDENTIALS_FILE=service_account.json
GOOGLE_SHEET_ID=your_sheet_id_here
```

## 5. Install and run

```bash
pip install -r requirements.txt
python main.py
```

The script will:
1. Fetch all premium subscribers from beehiiv (those with Stripe customer IDs)
2. Pull their full invoice/payment history from Stripe
3. Write everything to your Google Sheet with columns: Email, Stripe Customer ID, Subscriber Status, Premium Tiers, Invoice Amount, Payment Status, Invoice Date, etc.
