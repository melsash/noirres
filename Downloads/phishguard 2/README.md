#  PhishGuard
### Система анализа и предотвращения фишинг-атак в корпоративных сетях

---

##  Структура проекта

```
phishguard/
├── app.py                  ← Главный файл Flask (точка входа)
├── app_db.py               ← Инициализация SQLAlchemy
├── requirements.txt        ← Зависимости Python
├── README.md               ← Документация
│
├── models/                 ← Модели базы данных
│   ├── __init__.py
│   ├── scan_result.py      ← Таблица результатов сканирования URL
│   └── training_progress.py← Таблица прогресса обучения
│
├── utils/                  ← Бизнес-логика
│   ├── __init__.py
│   ├── url_analyzer.py     ← Анализ URL (47 проверок)
│   ├── stats.py            ← Статистика для дашборда
│   ├── simulator_data.py   ← Сценарии фишинг-симулятора
│   └── training_data.py    ← Модули и квизы обучения
│
├── templates/
│   └── index.html          ← Главная страница (Single Page App)
│
└── static/
    ├── css/style.css       ← Дополнительные стили
    └── js/main.js          ← Вспомогательный JS
```

---

##  Установка и запуск

### 1. Установить зависимости
```bash
pip install -r requirements.txt
```

### 2. Запустить приложение
```bash
python app.py
```

### 3. Открыть в браузере
```
http://127.0.0.1:8080
```

---

##  API Endpoints

| Метод | URL | Описание |
|-------|-----|----------|
| GET  | `/` | Главная страница |
| POST | `/api/analyze` | Анализ URL на фишинг |
| GET  | `/api/stats` | Статистика для дашборда |
| GET  | `/api/history` | История сканирований |
| GET  | `/api/simulator/scenarios` | Сценарии симулятора |
| POST | `/api/simulator/check` | Проверка ответа в симуляторе |
| GET  | `/api/training/modules` | Список обучающих модулей |
| GET  | `/api/training/quiz/<id>` | Вопросы квиза |
| POST | `/api/training/progress` | Сохранение прогресса |
| GET  | `/api/report` | Генерация отчёта |

---

##  Функционал

- **Дашборд** — живая статистика, графики атак, карта угроз
- **Анализ URL** — проверка по 10+ эвристическим признакам фишинга
- **Симулятор** — 4 реальных сценария атак с обратной связью
- **Обучение** — 6 интерактивных модулей с квизами
- **Отчёты** — экспорт статистики

---

##  Технологии

- **Backend**: Python 3.10+, Flask 3.0, SQLAlchemy, SQLite
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **БД**: SQLite (легко заменить на PostgreSQL)
