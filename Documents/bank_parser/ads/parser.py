import requests
from bs4 import BeautifulSoup
import hashlib

from .models import Ad
from .services import process_ad, send_telegram, format_message

URL = "https://kaspi.kz"
KEYWORDS = ["кредит", "рассрочка", "депозит"]


def get_hash(text):
    return hashlib.md5(text.encode()).hexdigest()


def parse_kaspi():
    print("Парсер запустился")

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(URL, headers=headers, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")
    html = str(soup)

    page_text = soup.get_text().lower()

    existing_ads = Ad.objects.filter(bank="kaspi")
    current_hashes = set()

    ads_blocks = soup.find_all("a")

    for block in ads_blocks:
        text = " ".join(block.stripped_strings)

        if not text:
            continue

        if len(text) < 10:
            continue

        text_lower = text.lower()

        for word in KEYWORDS:
            if word in text_lower:
                hash_value = get_hash(text)
                current_hashes.add(hash_value)

                process_ad("kaspi", text, URL, html)

    # DELETED
    for ad in existing_ads:
        if ad.hash not in current_hashes:
            ad.status = "DELETED"
            ad.save()

            send_telegram(" DELETED\n" + format_message(ad.bank, ad.text, ad.url))

def parse_halyk():
    print("Парсинг Halyk...")

    URL = "https://halykbank.kz"
    KEYWORDS = ["кредит", "депозит", "рассрочка"]

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(URL, headers=headers, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")
    html = str(soup)

    ads_blocks = soup.find_all("a")

    for block in ads_blocks:
        text = " ".join(block.stripped_strings)

        if not text:
            continue

        if len(text) < 10:
            continue

        text_lower = text.lower()

        for word in KEYWORDS:
            if word in text_lower:
                process_ad("halyk", text, URL, html)

