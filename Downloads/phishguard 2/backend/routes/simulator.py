"""
PhishGuard — API маршруты для симулятора атак
"""

from flask import Blueprint, jsonify, request
from backend.services.simulator_service import get_all_scenarios, get_scenario, check_answer

simulator_bp = Blueprint("simulator", __name__)


@simulator_bp.route("/scenarios", methods=["GET"])
def scenarios():
    """GET /api/simulator/scenarios — список сценариев"""
    return jsonify(get_all_scenarios()), 200


@simulator_bp.route("/scenarios/<int:scenario_id>", methods=["GET"])
def scenario_detail(scenario_id):
    """GET /api/simulator/scenarios/<id> — детали сценария"""
    s = get_scenario(scenario_id)
    if not s:
        return jsonify({"error": "Сценарий не найден"}), 404
    return jsonify(s), 200


@simulator_bp.route("/answer", methods=["POST"])
def answer():
    """
    POST /api/simulator/answer
    Body: { "scenario_id": 0, "answer": true }
    """
    data = request.get_json()
    if not data or "scenario_id" not in data or "answer" not in data:
        return jsonify({"error": "Укажите scenario_id и answer"}), 400

    result = check_answer(data["scenario_id"], data["answer"])
    return jsonify(result), 200
