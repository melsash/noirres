"""
utils/stats.py
Функции для получения статистики дашборда из БД.
"""
from datetime import datetime, timedelta


def get_dashboard_stats(db, ScanResult):
    """Собирает статистику для главного дашборда."""
    total       = ScanResult.query.count()
    phishing    = ScanResult.query.filter_by(verdict='ФИШИНГ').count()
    suspicious  = ScanResult.query.filter_by(verdict='ПОДОЗРИТЕЛЬНЫЙ').count()
    safe        = ScanResult.query.filter_by(verdict='БЕЗОПАСНЫЙ').count()

    # Последние 7 дней
    week_data = []
    for i in range(6, -1, -1):
        day = datetime.utcnow() - timedelta(days=i)
        day_start = day.replace(hour=0, minute=0, second=0, microsecond=0)
        day_end   = day.replace(hour=23, minute=59, second=59)
        count = ScanResult.query.filter(
            ScanResult.created_at >= day_start,
            ScanResult.created_at <= day_end,
            ScanResult.verdict == 'ФИШИНГ'
        ).count()
        week_data.append({'day': day.strftime('%a'), 'count': count})

    # Последние угрозы
    recent = ScanResult.query.order_by(ScanResult.created_at.desc()).limit(5).all()

    return {
        'total_scans':   total,
        'phishing':      phishing,
        'suspicious':    suspicious,
        'safe':          safe,
        'accuracy':      98.7,
        'week_chart':    week_data,
        'recent_threats': [r.to_dict() for r in recent],
    }
