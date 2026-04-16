"""
PhishGuard — API маршруты для дашборда
"""

from flask import Blueprint, jsonify
from backend.services.dashboard_service import get_dashboard_stats

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/stats", methods=["GET"])
def get_stats():
    """GET /api/dashboard/stats — статистика для дашборда"""
    stats = get_dashboard_stats()
    return jsonify(stats), 200
