"""
PhishGuard — Сервис симулятора фишинг-атак
"""

SCENARIOS = [
    {
        "id": 0,
        "name": "Поддельный банк",
        "difficulty": "easy",
        "difficulty_ru": "Лёгкий",
        "description": "Фишинговое письмо от имени банка",
        "from_display": "АТФ Банк Безопасность",
        "from_email": "security@atf-bank-secure.xyz",
        "real_from": "security@atfbank.kz",
        "subject": " Подтвердите вашу учётную запись — требуется действие",
        "body": """Уважаемый клиент,<br><br>
Мы обнаружили <strong>подозрительную активность</strong> в вашем аккаунте.
Для его защиты необходимо <strong>немедленно</strong> подтвердить личность.<br><br>
Если вы не подтвердите аккаунт в течение <strong>24 часов</strong>, он будет заблокирован.
<br><br>Нажмите кнопку ниже чтобы продолжить:""",
        "link_url": "http://atf-bank-secure.xyz/confirm?token=a8f3k2",
        "link_text": "Подтвердить аккаунт →",
        "is_phishing": True,
        "points": 100,
        "explanation": " ФИШИНГ! Признаки: домен atf-bank-secure.xyz (не официальный atfbank.kz), срочность '24 часа', HTTP без S, угроза блокировки."
    },
    {
        "id": 1,
        "name": "IT-поддержка",
        "difficulty": "medium",
        "difficulty_ru": "Средний",
        "description": "Письмо от 'системного администратора'",
        "from_display": "IT Helpdesk",
        "from_email": "admin@company-it-helpdesk.net",
        "real_from": "it@yourcompany.kz",
        "subject": "[IT] Обязательное обновление пароля корпоративного аккаунта",
        "body": """Здравствуйте,<br><br>
В рамках плановой проверки безопасности вам необходимо обновить корпоративный пароль.<br><br>
Перейдите по ссылке ниже и войдите с <strong>текущим паролем</strong> для его обновления:<br><br>
Срок действия ссылки: <strong>2 часа</strong>""",
        "link_url": "https://company-it-helpdesk.net/password-reset?user=employee",
        "link_text": "Обновить пароль",
        "is_phishing": True,
        "points": 150,
        "explanation": " ФИШИНГ! IT-отдел никогда не просит вводить текущий пароль. Домен company-it-helpdesk.net — не корпоративный."
    },
    {
        "id": 2,
        "name": "Уведомление Google",
        "difficulty": "easy",
        "difficulty_ru": "Лёгкий",
        "description": "Настоящее письмо от Google",
        "from_display": "Google",
        "from_email": "noreply@google.com",
        "real_from": "noreply@google.com",
        "subject": "Новый вход в ваш аккаунт Google",
        "body": """Здравствуйте,<br><br>
В ваш аккаунт Google выполнен вход с нового устройства.<br><br>
<strong>Устройство:</strong> Windows · Алматы, Казахстан<br>
<strong>Время:</strong> только что<br><br>
Если это были вы — ничего делать не нужно.<br>
Если нет — защитите аккаунт по ссылке ниже:""",
        "link_url": "https://myaccount.google.com/security",
        "link_text": "Проверить активность",
        "is_phishing": False,
        "points": 100,
        "explanation": " ЛЕГИТИМНОЕ! Признаки подлинности: официальный домен @google.com, ссылка на myaccount.google.com, нет угроз, нет запроса пароля."
    },
    {
        "id": 3,
        "name": "CEO Fraud",
        "difficulty": "hard",
        "difficulty_ru": "Сложный",
        "description": "Письмо якобы от директора компании",
        "from_display": "Айдар Сейткали (Директор)",
        "from_email": "ceo@yourcomp4ny.kz",
        "real_from": "ceo@yourcompany.kz",
        "subject": "Срочно — Конфиденциально",
        "body": """Привет,<br><br>
Я сейчас на важной встрече и не могу говорить по телефону.
Нужна срочная помощь — необходимо перевести <strong>500 000 тенге</strong> на счёт нового поставщика.<br><br>
Это <strong>конфиденциально</strong>, пока никому не говорите.
Реквизиты во вложении, переведите до конца рабочего дня.<br><br>
С уважением,<br>Айдар""",
        "link_url": "#",
        "link_text": " Открыть реквизиты.pdf",
        "is_phishing": True,
        "points": 200,
        "explanation": " CEO FRAUD! Признаки: домен yourcomp4ny.kz (4 вместо a), требование секретности, срочный перевод денег — классический BEC."
    },
]


def get_all_scenarios() -> list:
    return [{"id": s["id"], "name": s["name"], "difficulty": s["difficulty"],
             "difficulty_ru": s["difficulty_ru"], "description": s["description"]} for s in SCENARIOS]


def get_scenario(scenario_id: int) -> dict | None:
    return next((s for s in SCENARIOS if s["id"] == scenario_id), None)


def check_answer(scenario_id: int, answer: bool) -> dict:
    """Проверяет ответ пользователя и возвращает результат."""
    scenario = get_scenario(scenario_id)
    if not scenario:
        return {"error": "Сценарий не найден"}

    correct = answer == scenario["is_phishing"]
    return {
        "correct": correct,
        "is_phishing": scenario["is_phishing"],
        "explanation": scenario["explanation"],
        "points": scenario["points"] if correct else 0,
    }
