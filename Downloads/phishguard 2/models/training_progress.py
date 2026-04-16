"""
Модель базы данных: прогресс обучения сотрудников
"""
from datetime import datetime
from app_db import db


class TrainingProgress(db.Model):
    __tablename__ = 'training_progress'

    id         = db.Column(db.Integer, primary_key=True)
    user_id    = db.Column(db.String(100), default='default')
    module_id  = db.Column(db.String(100), nullable=False)
    score      = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)
