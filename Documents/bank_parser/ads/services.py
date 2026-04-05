import requests
import hashlib
import logging

logger = logging.getLogger(__name__)

from .models import Ad, AdHistory

import os

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")


def send_telegram(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, json={
        "chat_id": CHAT_ID,
        "text": text
    })


def format_message(bank, text, url):
    return f"""
🏦 {bank.upper()}

💰 {text}

🔗 {url}
"""


def get_hash(text):
    return hashlib.md5(text.encode()).hexdigest()

def process_ad(bank, text, url, html=None):
    ad = Ad.objects.filter(bank=bank, text=text).first()

    if not ad:
        logger.info(f"New ad: {bank} - {text}")
        # NEW
        Ad.objects.create(
            bank=bank,
            text=text,
            url=url,
            status="NEW",
            html=html
        )

        AdHistory.objects.create(
            bank=bank,
            text=text,
            url=url,
            status="NEW"
        )

        send_telegram(format_message(bank, text, url))

    else:
        if ad.text != text:
            logger.info(f"Updated ad: {bank} - {text}")
            # UPDATED
            ad.text = text
            ad.status = "UPDATED"
            ad.html = html
            ad.save()

            last_history = AdHistory.objects.filter(url=url).order_by("-created_at").first()

            if not last_history or last_history.text != text:
                AdHistory.objects.create(
                    bank=bank,
                    text=text,
                    url=url,
                    status="UPDATED"
                )

            send_telegram(format_message(bank, text, url))