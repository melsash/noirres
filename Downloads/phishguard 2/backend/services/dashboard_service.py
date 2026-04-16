"""
PhishGuard — Сервис статистики и дашборда
"""

import json
import os
from datetime import datetime, timedelta
import random

DATA_FILE = os.path.join(os.path.dirname(__file__), "../../data/stats.json")


def _load_data() -> dict:
    """Загружает статистику из файла (или возвращает дефолтную)."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return _default_data()


def _save_data(data: dict):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _default_data() -> dict:
    return {
        "total_scanned": 12847,
        "phishing_detected": 347,
        "suspicious": 89,
        "blocked_today": 23,
        "accuracy": 98.7,
        "weekly_attacks": [40, 65, 45, 90, 70, 30, 55],
        "recent_threats": [
            {"url": "secure-bank-login.xyz", "type": "PHISHING", "target": "АТФ Банк", "time": "00:02"},
            {"url": "corporate-docs-share.net", "type": "SUSPICIOUS", "target": "Корп. сеть", "time": "00:14"},
            {"url": "paypa1-confirm.ru", "type": "PHISHING", "target": "PayPal", "time": "00:31"},
            {"url": "docs.google.com", "type": "SAFE", "target": "—", "time": "00:45"},
            {"url": "microsoft365-login.info", "type": "PHISHING", "target": "Microsoft", "time": "01:02"},
        ],
        "top_threats": [
            {"domain": "paypa1-confirm.ru", "target": "PayPal", "type": "Подмена букв", "risk": "HIGH"},
            {"domain": "secure-bank-loginz.xyz", "target": "АТФ Банк", "type": "Поддельная форма", "risk": "HIGH"},
            {"domain": "microsoft365-login.info", "target": "Microsoft", "type": "Clone сайт", "risk": "MEDIUM"},
            {"domain": "corporate-docs-share.net", "target": "Корп. сеть", "type": "Spear phishing", "risk": "MEDIUM"},
            {"domain": "kaspi-bonus-2024.kz", "target": "Kaspi.kz", "type": "Мошенничество", "risk": "HIGH"},
        ],
        "attack_sources": [
            {"country": "Нигерия", "pct": 32},
            {"country": "Китай", "pct": 24},
            {"country": "Россия", "pct": 18},
            {"country": "Другие", "pct": 26},
        ],
    }


def get_dashboard_stats() -> dict:
    return _load_data()


def increment_scan(verdict: str):
    """Обновляет статистику после каждого скана."""
    data = _load_data()
    data["total_scanned"] += 1
    if verdict == "PHISHING":
        data["phishing_detected"] += 1
        data["blocked_today"] += 1
    elif verdict == "SUSPICIOUS":
        data["suspicious"] += 1
    _save_data(data)
