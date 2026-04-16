"""
PhishGuard — Тесты для backend сервисов
Запуск: python -m pytest tests/ -v
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from backend.services.phishing_analyzer import analyze_url, get_domain, get_entropy
from backend.services.simulator_service import get_scenario, check_answer, get_all_scenarios
from backend.services.training_service import get_all_modules, get_quiz


# Тесты анализатора URL 

class TestURLAnalyzer:

    def test_phishing_detected(self):
        result = analyze_url("http://paypa1-secure.xyz/login")
        assert result["verdict"] == "PHISHING"
        assert result["risk_score"] >= 60

    def test_safe_url(self):
        result = analyze_url("https://www.google.com")
        assert result["verdict"] == "SAFE"
        assert result["risk_score"] < 30

    def test_https_check(self):
        result = analyze_url("http://example.com")
        https_indicator = next(i for i in result["indicators"] if i["name"] == "HTTPS")
        assert https_indicator["status"] == "danger"

    def test_suspicious_tld(self):
        result = analyze_url("https://somesite.xyz")
        assert result["risk_score"] > 0

    def test_blacklisted_domain(self):
        result = analyze_url("http://paypa1-secure.xyz")
        assert result["details"]["blacklisted"] == True
        assert result["risk_score"] >= 60

    def test_result_has_required_fields(self):
        result = analyze_url("https://github.com")
        required = ["url", "domain", "risk_score", "verdict", "indicators", "details", "analyzed_at"]
        for field in required:
            assert field in result, f"Поле '{field}' отсутствует в результате"

    def test_get_domain(self):
        assert get_domain("https://www.google.com/path") == "google.com"
        assert get_domain("http://sub.example.com") == "sub.example.com"

    def test_entropy(self):
        assert get_entropy("aaaaaa") < 1.0
        assert get_entropy("a1b2c3d4e5") > 2.5


# Тесты симулятора

class TestSimulator:

    def test_get_all_scenarios(self):
        scenarios = get_all_scenarios()
        assert len(scenarios) > 0
        assert "id" in scenarios[0]
        assert "name" in scenarios[0]

    def test_correct_phishing_answer(self):
        result = check_answer(0, True)  # Сценарий 0 — фишинг, ответ True
        assert result["correct"] == True
        assert result["points"] > 0

    def test_wrong_answer(self):
        result = check_answer(0, False)
        assert result["correct"] == False
        assert result["points"] == 0

    def test_legit_scenario(self):
        result = check_answer(2, False)  # Сценарий 2 — легитимный
        assert result["correct"] == True

    def test_invalid_scenario(self):
        result = check_answer(999, True)
        assert "error" in result


#  Тесты обучения 

class TestTraining:

    def test_modules_loaded(self):
        modules = get_all_modules()
        assert len(modules) == 6

    def test_quiz_exists(self):
        quiz = get_quiz("basics")
        assert len(quiz) > 0
        assert "question" in quiz[0]
        assert "options" in quiz[0]
        assert "correct" in quiz[0]

    def test_quiz_answers_valid(self):
        quiz = get_quiz("url")
        for q in quiz:
            assert 0 <= q["correct"] < len(q["options"])


#  Запуск напрямую 
if __name__ == "__main__":
    print("Запуск тестов PhishGuard...\n")
    errors = 0

    tests = [
        ("analyze phishing", lambda: analyze_url("http://paypa1-secure.xyz/login")["verdict"] == "PHISHING"),
        ("analyze safe", lambda: analyze_url("https://google.com")["verdict"] == "SAFE"),
        ("simulator answer", lambda: check_answer(0, True)["correct"] == True),
        ("modules count", lambda: len(get_all_modules()) == 6),
        ("quiz basics", lambda: len(get_quiz("basics")) > 0),
    ]

    for name, test_fn in tests:
        try:
            result = test_fn()
            status = " PASS" if result else " FAIL"
            if not result:
                errors += 1
        except Exception as e:
            status = f" ERROR: {e}"
            errors += 1
        print(f"  {status} — {name}")

    print(f"\n{' Все тесты прошли!' if errors == 0 else f' Ошибок: {errors}'}")
