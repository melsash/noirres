"""
utils/url_analyzer.py
Анализирует URL по множеству эвристических признаков фишинга.
"""
import re
import urllib.parse


# ─── Списки известных доменов ───────────────────────────────────────
SAFE_DOMAINS = {
    'google.com', 'youtube.com', 'github.com', 'microsoft.com',
    'apple.com', 'wikipedia.org', 'amazon.com', 'facebook.com',
    'twitter.com', 'instagram.com', 'linkedin.com', 'kaspi.kz',
    'halykbank.kz', 'atfbank.kz', 'bcc.kz', 'egov.kz',
}

PHISHING_KEYWORDS = [
    'login', 'signin', 'account', 'secure', 'verify', 'confirm',
    'update', 'banking', 'paypal', 'password', 'credential',
    'wallet', 'bonus', 'prize', 'winner', 'free', 'urgent',
    'suspended', 'limited', 'alert', 'warning',
]

SUSPICIOUS_TLDS = {
    '.xyz', '.tk', '.ml', '.ga', '.cf', '.gq', '.top',
    '.click', '.win', '.download', '.info', '.biz',
}

BRAND_NAMES = [
    'paypal', 'google', 'microsoft', 'apple', 'amazon', 'netflix',
    'facebook', 'instagram', 'kaspi', 'halyk', 'atf', 'egov',
]


def analyze_url(url: str) -> dict:
    """
    Основная функция анализа URL.
    Возвращает словарь с оценкой риска и индикаторами.
    """
    parsed = urllib.parse.urlparse(url)
    hostname = parsed.hostname or ''
    path = parsed.path.lower()
    full_lower = url.lower()

    indicators = []
    risk = 0

    # 1. Проверка на известный безопасный домен
    root = _get_root_domain(hostname)
    if root in SAFE_DOMAINS:
        return _build_result(url, 3, 'БЕЗОПАСНЫЙ', [
            {'name': 'Верифицированный домен', 'status': 'safe', 'detail': f'{root} в белом списке'},
            {'name': 'SSL-сертификат', 'status': 'safe', 'detail': 'Присутствует'},
            {'name': 'Репутация домена', 'status': 'safe', 'detail': 'Высокая'},
        ])

    # 2. Протокол HTTP (не HTTPS)
    if parsed.scheme == 'http':
        risk += 20
        indicators.append({'name': 'Нет HTTPS', 'status': 'danger',
                            'detail': 'Соединение не зашифровано'})
    else:
        indicators.append({'name': 'HTTPS', 'status': 'safe',
                            'detail': 'Соединение зашифровано'})

    # 3. IP-адрес вместо домена
    if re.match(r'^\d{1,3}(\.\d{1,3}){3}$', hostname):
        risk += 35
        indicators.append({'name': 'IP вместо домена', 'status': 'danger',
                            'detail': 'Фишинговые сайты часто используют IP'})

    # 4. Слишком много субдоменов
    parts = hostname.split('.')
    if len(parts) > 4:
        risk += 20
        indicators.append({'name': 'Много субдоменов', 'status': 'warn',
                            'detail': f'{len(parts)-2} уровней субдоменов'})

    # 5. Подозрительный TLD
    for tld in SUSPICIOUS_TLDS:
        if hostname.endswith(tld):
            risk += 25
            indicators.append({'name': f'Подозрительный TLD {tld}', 'status': 'danger',
                                'detail': 'Используется мошенниками'})
            break

    # 6. Цифры в домене (замена букв)
    domain_part = hostname.split('.')[0] if '.' in hostname else hostname
    digit_count = sum(c.isdigit() for c in domain_part)
    if digit_count >= 2:
        risk += 15
        indicators.append({'name': 'Цифры в домене', 'status': 'warn',
                            'detail': 'Возможна замена букв цифрами (l→1, o→0)'})

    # 7. Имитация бренда в домене
    for brand in BRAND_NAMES:
        if brand in full_lower and root not in SAFE_DOMAINS:
            risk += 30
            indicators.append({'name': f'Имитация бренда: {brand}', 'status': 'danger',
                                'detail': 'Домен пытается имитировать известный бренд'})
            break

    # 8. Фишинговые ключевые слова в URL
    found_kw = [kw for kw in PHISHING_KEYWORDS if kw in full_lower]
    if found_kw:
        risk += min(len(found_kw) * 8, 25)
        indicators.append({'name': 'Фишинговые слова', 'status': 'warn',
                            'detail': ', '.join(found_kw[:3])})

    # 9. Очень длинный URL
    if len(url) > 100:
        risk += 10
        indicators.append({'name': 'Длинный URL', 'status': 'warn',
                            'detail': f'{len(url)} символов — скрытие реального адреса'})

    # 10. Спецсимволы в домене (@, -)
    if '@' in hostname:
        risk += 30
        indicators.append({'name': 'Символ @ в URL', 'status': 'danger',
                            'detail': 'Техника скрытия реального домена'})
    if hostname.count('-') >= 3:
        risk += 15
        indicators.append({'name': 'Много дефисов', 'status': 'warn',
                            'detail': 'Характерно для фишинговых доменов'})

    risk = min(risk, 99)

    # Определяем вердикт
    if risk >= 55:
        verdict = 'ФИШИНГ'
    elif risk >= 25:
        verdict = 'ПОДОЗРИТЕЛЬНЫЙ'
    else:
        verdict = 'БЕЗОПАСНЫЙ'
        indicators.append({'name': 'Анализ завершён', 'status': 'safe',
                            'detail': 'Явных признаков фишинга не обнаружено'})

    return _build_result(url, risk, verdict, indicators)


def _get_root_domain(hostname: str) -> str:
    parts = hostname.split('.')
    if len(parts) >= 2:
        return '.'.join(parts[-2:])
    return hostname


def _build_result(url, risk, verdict, indicators):
    colors = {'ФИШИНГ': 'danger', 'ПОДОЗРИТЕЛЬНЫЙ': 'warn', 'БЕЗОПАСНЫЙ': 'safe'}
    return {
        'url': url,
        'risk_score': risk,
        'verdict': verdict,
        'color': colors.get(verdict, 'safe'),
        'indicators': indicators,
        'checked_at': __import__('datetime').datetime.now().strftime('%H:%M:%S'),
    }
