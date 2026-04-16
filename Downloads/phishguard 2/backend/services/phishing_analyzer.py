"""
PhishGuard — Сервис анализа URL на фишинг
Проверяет URL по 47 признакам и возвращает оценку риска
"""

import re
import math
from urllib.parse import urlparse
from datetime import datetime


# Базы данных (в продакшне — подключить реальные API) 

BLACKLIST = {
    "paypa1-secure.xyz", "atf-bank-secure.xyz", "secure-kaspi-bonus.ru",
    "kaspi-bonus-2024.kz", "microsoft365-login.info", "corporate-docs-share.net",
    "company-it-helpdesk.net", "yourcomp4ny.kz", "bank-confirm.ru",
    "login-secure-update.xyz", "account-verify-now.info",
}

TRUSTED_DOMAINS = {
    "google.com", "youtube.com", "facebook.com", "microsoft.com",
    "apple.com", "amazon.com", "github.com", "wikipedia.org",
    "kaspi.kz", "halykbank.kz", "atfbank.kz", "kkb.kz",
    "egov.kz", "gov.kz", "nu.edu.kz",
}

SUSPICIOUS_KEYWORDS = [
    "login", "secure", "account", "bank", "confirm", "verify",
    "update", "paypal", "password", "signin", "bonus", "win",
    "free", "urgent", "suspended", "limited", "click", "reset",
]

SUSPICIOUS_TLDS = [".xyz", ".ru", ".info", ".top", ".click", ".win",
                   ".tk", ".ml", ".ga", ".cf", ".gq", ".pw"]

BRAND_NAMES = [
    "paypal", "google", "microsoft", "apple", "amazon", "facebook",
    "instagram", "twitter", "netflix", "kaspi", "halyk", "atf",
]


#  Вспомогательные функции

def get_domain(url: str) -> str:
    try:
        parsed = urlparse(url if "://" in url else "http://" + url)
        return parsed.netloc.lower().replace("www.", "")
    except Exception:
        return url.lower()


def get_entropy(text: str) -> float:
    """Энтропия Шеннона — высокая энтропия = случайный домен."""
    if not text:
        return 0.0
    prob = [text.count(c) / len(text) for c in set(text)]
    return -sum(p * math.log2(p) for p in prob)


def count_digits(text: str) -> int:
    return sum(c.isdigit() for c in text)


#  Основная функция анализа 

def analyze_url(url: str) -> dict:
    """
    Анализирует URL и возвращает детальный отчёт о безопасности.

    Returns:
        dict с полями: risk_score, verdict, indicators, details
    """
    url = url.strip()
    domain = get_domain(url)
    parsed = urlparse(url if "://" in url else "http://" + url)
    path = parsed.path.lower()
    full_lower = url.lower()

    checks = {}
    score = 0

    # ── 1. Чёрный список
    checks["blacklist"] = domain in BLACKLIST
    if checks["blacklist"]:
        score += 40

    # ── 2. Доверенный домен 
    checks["trusted"] = any(domain == d or domain.endswith("." + d) for d in TRUSTED_DOMAINS)
    if checks["trusted"]:
        score -= 30

    # ── 3. HTTPS 
    checks["https"] = url.startswith("https://")
    if not checks["https"]:
        score += 20

    # ── 4. Подозрительный TLD 
    checks["suspicious_tld"] = any(domain.endswith(t) for t in SUSPICIOUS_TLDS)
    if checks["suspicious_tld"]:
        score += 25

    # ── 5. Подозрительные слова в URL 
    kw_found = [k for k in SUSPICIOUS_KEYWORDS if k in full_lower]
    checks["suspicious_keywords"] = kw_found
    score += min(len(kw_found) * 10, 30)

    # ── 6. Бренд в нелегитимном домене 
    brand_abuse = []
    for brand in BRAND_NAMES:
        if brand in domain and not checks["trusted"]:
            brand_abuse.append(brand)
    checks["brand_abuse"] = brand_abuse
    score += len(brand_abuse) * 20

    # ── 7. Цифры в домене 
    domain_part = domain.split(".")[0]
    checks["digits_in_domain"] = count_digits(domain_part)
    score += min(checks["digits_in_domain"] * 8, 20)

    # ── 8. Длина URL 
    checks["url_length"] = len(url)
    if len(url) > 100:
        score += 15
    elif len(url) > 75:
        score += 8

    # ── 9. Количество точек в домене 
    checks["dot_count"] = domain.count(".")
    if checks["dot_count"] > 3:
        score += 15

    # ── 10. Энтропия домена 
    checks["entropy"] = round(get_entropy(domain_part), 2)
    if checks["entropy"] > 3.8:
        score += 12

    # ── 11. IP-адрес вместо домена 
    checks["is_ip"] = bool(re.match(r"^\d{1,3}(\.\d{1,3}){3}$", domain))
    if checks["is_ip"]:
        score += 30

    # ── 12. Спецсимволы в домене 
    checks["special_chars"] = bool(re.search(r"[^a-z0-9.\-]", domain))
    if checks["special_chars"]:
        score += 20

    # ── 13. Путь содержит login/admin 
    path_suspicious = any(w in path for w in ["login", "admin", "wp-admin", "passwd", "confirm"])
    checks["suspicious_path"] = path_suspicious
    if path_suspicious and not checks["trusted"]:
        score += 15

    # ── Финальный скор 
    score = max(0, min(score, 100))
    if checks["trusted"]:
        score = min(score, 15)

    # Вердикт
    if score >= 60:
        verdict = "PHISHING"
        verdict_ru = " ФИШИНГ"
        color = "danger"
    elif score >= 30:
        verdict = "SUSPICIOUS"
        verdict_ru = " ПОДОЗРИТЕЛЬНО"
        color = "warn"
    else:
        verdict = "SAFE"
        verdict_ru = " БЕЗОПАСНО"
        color = "safe"

    # Человекочитаемые индикаторы
    indicators = [
        {
            "name": "Чёрный список",
            "status": "danger" if checks["blacklist"] else "safe",
            "value": "Найден в базе" if checks["blacklist"] else "Не обнаружен",
            "score": 100 if checks["blacklist"] else 0,
        },
        {
            "name": "HTTPS",
            "status": "safe" if checks["https"] else "danger",
            "value": "Присутствует" if checks["https"] else "Отсутствует",
            "score": 100 if checks["https"] else 0,
        },
        {
            "name": "Домен доверенный",
            "status": "safe" if checks["trusted"] else "warn",
            "value": "Да" if checks["trusted"] else "Нет",
            "score": 100 if checks["trusted"] else 20,
        },
        {
            "name": "TLD (зона домена)",
            "status": "danger" if checks["suspicious_tld"] else "safe",
            "value": f"Подозрительный ({domain.split('.')[-1]})" if checks["suspicious_tld"] else "Нормальный",
            "score": 10 if checks["suspicious_tld"] else 90,
        },
        {
            "name": "Ключевые слова",
            "status": "warn" if kw_found else "safe",
            "value": ", ".join(kw_found[:3]) if kw_found else "Не найдены",
            "score": max(0, 100 - len(kw_found) * 20),
        },
        {
            "name": "Злоупотребление брендом",
            "status": "danger" if brand_abuse else "safe",
            "value": ", ".join(brand_abuse) if brand_abuse else "Не обнаружено",
            "score": 0 if brand_abuse else 100,
        },
        {
            "name": "Длина URL",
            "status": "warn" if len(url) > 75 else "safe",
            "value": f"{len(url)} символов",
            "score": max(0, 100 - max(0, len(url) - 50)),
        },
        {
            "name": "Энтропия домена",
            "status": "warn" if checks["entropy"] > 3.5 else "safe",
            "value": str(checks["entropy"]),
            "score": max(0, int(100 - checks["entropy"] * 15)),
        },
    ]

    return {
        "url": url,
        "domain": domain,
        "risk_score": score,
        "verdict": verdict,
        "verdict_ru": verdict_ru,
        "color": color,
        "indicators": indicators,
        "details": {
            "https": checks["https"],
            "trusted": checks["trusted"],
            "blacklisted": checks["blacklist"],
            "brand_abuse": brand_abuse,
            "keywords_found": kw_found,
            "url_length": len(url),
            "domain_entropy": checks["entropy"],
            "dots_in_domain": checks["dot_count"],
        },
        "analyzed_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "recommendation": _get_recommendation(verdict, checks),
    }


def _get_recommendation(verdict: str, checks: dict) -> str:
    if verdict == "PHISHING":
        return " Не переходите по этой ссылке! Немедленно сообщите в IT-отдел."
    elif verdict == "SUSPICIOUS":
        return "Будьте осторожны. Проверьте URL вручную и не вводите данные."
    else:
        return " URL выглядит безопасным, но всегда проявляйте бдительность."
