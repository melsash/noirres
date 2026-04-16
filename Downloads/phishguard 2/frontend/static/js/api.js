/**
 * PhishGuard — Основной JS модуль
 * Обращается к Flask API для реальных данных
 */

const API = {
  BASE: window.location.origin,

  async scanURL(url) {
    const res = await fetch(`${this.BASE}/api/analyzer/scan`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url }),
    });
    return res.json();
  },

  async getStats() {
    const res = await fetch(`${this.BASE}/api/dashboard/stats`);
    return res.json();
  },

  async getModules() {
    const res = await fetch(`${this.BASE}/api/training/modules`);
    return res.json();
  },

  async getQuiz(moduleId) {
    const res = await fetch(`${this.BASE}/api/training/quiz/${moduleId}`);
    return res.json();
  },

  async getScenarios() {
    const res = await fetch(`${this.BASE}/api/simulator/scenarios`);
    return res.json();
  },

  async getScenario(id) {
    const res = await fetch(`${this.BASE}/api/simulator/scenarios/${id}`);
    return res.json();
  },

  async submitAnswer(scenarioId, answer) {
    const res = await fetch(`${this.BASE}/api/simulator/answer`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ scenario_id: scenarioId, answer }),
    });
    return res.json();
  },
};
