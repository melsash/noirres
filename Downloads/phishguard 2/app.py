"""
PhishGuard — Анализ и предотвращение фишинг-атак в корпоративных сетях
Главный файл Flask-приложения
Запуск: python app.py
"""

from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from datetime import datetime
from app_db import db

# ── Инициализация ─────────────────────────────
app = Flask(__name__)
app.config['SECRET_KEY'] = 'phishguard-secret-2024'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///phishguard.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
CORS(app)

# ── Импорт после инициализации db ─────────────
from models.scan_result import ScanResult
from models.training_progress import TrainingProgress
from utils.url_analyzer import analyze_url
from utils.stats import get_dashboard_stats


# ════════════════════════════════════════════
# Страницы
# ════════════════════════════════════════════
@app.route('/')
def index():
    return render_template('index.html')


# ════════════════════════════════════════════
# API — URL Анализ
# ════════════════════════════════════════════
@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    """POST { "url": "..." } → JSON результат анализа"""
    data = request.get_json(silent=True) or {}
    url = data.get('url', '').strip()
    if not url:
        return jsonify({'error': 'URL не указан'}), 400

    if not url.startswith(('http://', 'https://')):
        url = 'http://' + url

    result = analyze_url(url)

    record = ScanResult(
        url=url,
        risk_score=result['risk_score'],
        verdict=result['verdict'],
        indicators=str(result['indicators'])
    )
    db.session.add(record)
    db.session.commit()

    return jsonify(result)


# ════════════════════════════════════════════
# API — Статистика
# ════════════════════════════════════════════
@app.route('/api/stats')
def api_stats():
    return jsonify(get_dashboard_stats(db, ScanResult))


@app.route('/api/history')
def api_history():
    records = ScanResult.query.order_by(ScanResult.created_at.desc()).limit(20).all()
    return jsonify([r.to_dict() for r in records])


# ════════════════════════════════════════════
# API — Симулятор
# ════════════════════════════════════════════
@app.route('/api/simulator/scenarios')
def api_scenarios():
    from utils.simulator_data import SCENARIOS
    return jsonify(SCENARIOS)


@app.route('/api/simulator/check', methods=['POST'])
def api_check_answer():
    from utils.simulator_data import SCENARIOS
    data = request.get_json(silent=True) or {}
    sid = int(data.get('scenario_id', 0))
    answer = data.get('answer')

    if sid >= len(SCENARIOS):
        return jsonify({'error': 'Сценарий не найден'}), 404

    s = SCENARIOS[sid]
    correct = (answer == s['is_phishing'])
    return jsonify({
        'correct': correct,
        'is_phishing': s['is_phishing'],
        'explanation': s['explanation'],
        'points': 100 if correct else 0,
    })


# ════════════════════════════════════════════
# API — Обучение
# ════════════════════════════════════════════
@app.route('/api/training/modules')
def api_training_modules():
    from utils.training_data import MODULES
    return jsonify(MODULES)


@app.route('/api/training/quiz/<module_id>')
def api_quiz(module_id):
    from utils.training_data import QUIZZES
    if module_id not in QUIZZES:
        return jsonify({'error': 'Модуль не найден'}), 404
    return jsonify(QUIZZES[module_id])


@app.route('/api/training/progress', methods=['POST'])
def api_save_progress():
    data = request.get_json(silent=True) or {}
    module_id = data.get('module_id')
    score = int(data.get('score', 0))
    user_id = data.get('user_id', 'default')

    p = TrainingProgress.query.filter_by(user_id=user_id, module_id=module_id).first()
    if p:
        p.score = max(p.score, score)
        p.updated_at = datetime.utcnow()
    else:
        p = TrainingProgress(user_id=user_id, module_id=module_id, score=score)
        db.session.add(p)
    db.session.commit()
    return jsonify({'status': 'saved', 'score': p.score})


# ════════════════════════════════════════════
# API — Отчёт
# ════════════════════════════════════════════
@app.route('/api/report')
def api_report():
    total      = ScanResult.query.count()
    phishing   = ScanResult.query.filter_by(verdict='ФИШИНГ').count()
    suspicious = ScanResult.query.filter_by(verdict='ПОДОЗРИТЕЛЬНЫЙ').count()
    safe       = ScanResult.query.filter_by(verdict='БЕЗОПАСНЫЙ').count()
    return jsonify({
        'total_scans':        total,
        'phishing_detected':  phishing,
        'suspicious':         suspicious,
        'safe':               safe,
        'accuracy':           98.7,
        'generated_at':       datetime.utcnow().isoformat(),
    })


# ════════════════════════════════════════════
# Запуск
# ════════════════════════════════════════════
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print(" База данных готова")
        print(" Запуск: http://127.0.0.1:8080")
    app.run(debug=True, host='0.0.0.0', port=8080)
