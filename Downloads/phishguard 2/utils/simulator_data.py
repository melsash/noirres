"""
utils/simulator_data.py
Сценарии для симулятора фишинг-атак.
"""

SCENARIOS = [
    {
        "id": 0,
        "title": "Поддельный банк",
        "difficulty": "easy",
        "from_display": "ATF Bank Security <security@atf-bank-secure.xyz>",
        "real_from": "security@atfbank.kz",
        "subject": " Подтвердите вашу учётную запись — 24 часа",
        "body": (
            "Уважаемый клиент,<br><br>"
            "Мы обнаружили <strong>подозрительную активность</strong> в вашем аккаунте. "
            "Для его защиты необходимо <strong>немедленно</strong> подтвердить личность.<br><br>"
            "Если вы не подтвердите аккаунт в течение <strong>24 часов</strong>, "
            "он будет <strong style='color:red'>навсегда заблокирован</strong>.<br><br>"
        ),
        "link_url": "http://atf-bank-secure.xyz/confirm",
        "link_text": "Подтвердить аккаунт →",
        "is_phishing": True,
        "explanation": (
            " ФИШИНГ! Признаки: домен atf-bank-secure.xyz (не официальный atfbank.kz), "
            "HTTP без шифрования, искусственная срочность ('24 часа'), угроза блокировки — "
            "классические техники давления на жертву."
        )
    },
    {
        "id": 1,
        "title": "IT-поддержка",
        "difficulty": "medium",
        "from_display": "IT Help Desk <admin@company-it-helpdesk.net>",
        "real_from": "it@yourcompany.kz",
        "subject": "[IT] Обязательное обновление пароля",
        "body": (
            "Здравствуйте,<br><br>"
            "В рамках плановой проверки безопасности вам необходимо обновить корпоративный пароль.<br><br>"
            "Перейдите по ссылке ниже и <strong>введите текущий пароль</strong> для верификации:<br><br>"
        ),
        "link_url": "https://company-it-helpdesk.net/password-reset",
        "link_text": "Обновить пароль",
        "is_phishing": True,
        "explanation": (
            " ФИШИНГ! IT-отдел никогда не просит ввести старый пароль. "
            "Домен не корпоративный. Настоящий IT-отдел использует внутренние системы."
        )
    },
    {
        "id": 2,
        "title": "Google — уведомление",
        "difficulty": "easy",
        "from_display": "Google <noreply@google.com>",
        "real_from": "noreply@google.com",
        "subject": "Новый вход в ваш аккаунт Google",
        "body": (
            "Здравствуйте,<br><br>"
            "В ваш аккаунт Google выполнен вход с нового устройства.<br><br>"
            "Устройство: Windows · Алматы, Казахстан<br>"
            "Время: только что<br><br>"
            "Если это были вы — ничего делать не нужно.<br>"
            "Если нет — защитите аккаунт:<br><br>"
        ),
        "link_url": "https://myaccount.google.com/security",
        "link_text": "Проверить активность",
        "is_phishing": False,
        "explanation": (
            "ЛЕГИТИМНОЕ письмо! Отправитель — официальный домен google.com, "
            "ссылка ведёт на myaccount.google.com, нет угроз и искусственной срочности. "
            "Именно так выглядят настоящие уведомления Google."
        )
    },
    {
        "id": 3,
        "title": "CEO Fraud",
        "difficulty": "hard",
        "from_display": "Директор Асанов А. <ceo@yourcomp4ny.kz>",
        "real_from": "ceo@yourcompany.kz",
        "subject": "Срочно — конфиденциально",
        "body": (
            "Привет,<br><br>"
            "Я сейчас на встрече и не могу говорить по телефону. "
            "Нужна срочная помощь — переведите <strong>500 000 тенге</strong> "
            "на счёт нового поставщика до конца дня.<br><br>"
            "<em>Это конфиденциально, никому не говорите до завтра.</em> "
            "Реквизиты во вложении.<br><br>"
            "С уважением,<br>Директор"
        ),
        "link_url": "#",
        "link_text": " Открыть реквизиты.pdf",
        "is_phishing": True,
        "explanation": (
            " CEO FRAUD! Домен 'yourcomp4ny' (4 вместо буквы 'a'). "
            "Просьба перевести деньги, запрет рассказывать коллегам, срочность — "
            "классические признаки атаки типа Business Email Compromise (BEC)."
        )
    },
]
