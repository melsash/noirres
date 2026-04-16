"""
PhishGuard — API маршруты для анализатора URL
"""

from flask import Blueprint, request, jsonify
from backend.services.phishing_analyzer import analyze_url
from backend.services.dashboard_service import increment_scan

analyzer_bp = Blueprint("analyzer", __name__)


@analyzer_bp.route("/scan", methods=["POST"])
def scan_url():
    """
    POST /api/analyzer/scan
    Body: { "url": "https://example.com" }
    Returns: детальный отчёт анализа
    """
    data = request.get_json()
    if not data or "url" not in data:
        return jsonify({"error": "Укажите URL для анализа"}), 400

    url = data["url"].strip()
    if not url:
        return jsonify({"error": "URL не может быть пустым"}), 400

    result = analyze_url(url)
    increment_scan(result["verdict"])
    return jsonify(result), 200


@analyzer_bp.route("/batch", methods=["POST"])
def batch_scan():
    """
    POST /api/analyzer/batch
    Body: { "urls": ["url1", "url2", ...] }
    Returns: список результатов
    """
    data = request.get_json()
    if not data or "urls" not in data:
        return jsonify({"error": "Укажите список URLs"}), 400

    urls = data["urls"][:20]  # Максимум 20 URL за раз
    results = []
    for url in urls:
        result = analyze_url(url.strip())
        increment_scan(result["verdict"])
        results.append(result)

    return jsonify({"results": results, "total": len(results)}), 200
