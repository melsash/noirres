"""
PhishGuard — API маршруты для обучения
"""

from flask import Blueprint, jsonify, request
from backend.services.training_service import get_all_modules, get_module, get_quiz

training_bp = Blueprint("training", __name__)


@training_bp.route("/modules", methods=["GET"])
def modules():
    """GET /api/training/modules — все модули обучения"""
    return jsonify(get_all_modules()), 200


@training_bp.route("/modules/<module_id>", methods=["GET"])
def module_detail(module_id):
    """GET /api/training/modules/<id> — конкретный модуль"""
    m = get_module(module_id)
    if not m:
        return jsonify({"error": "Модуль не найден"}), 404
    return jsonify(m), 200


@training_bp.route("/quiz/<module_id>", methods=["GET"])
def quiz(module_id):
    """GET /api/training/quiz/<module_id> — вопросы квиза"""
    questions = get_quiz(module_id)
    if not questions:
        return jsonify({"error": "Квиз не найден"}), 404
    return jsonify({"module_id": module_id, "questions": questions}), 200
