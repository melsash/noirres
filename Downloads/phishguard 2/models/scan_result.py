"""
Модель базы данных: результаты сканирования URL
"""
from datetime import datetime
from app_db import db


class ScanResult(db.Model):
    __tablename__ = 'scan_results'

    id          = db.Column(db.Integer, primary_key=True)
    url         = db.Column(db.String(2048), nullable=False)
    risk_score  = db.Column(db.Integer, default=0)
    verdict     = db.Column(db.String(50), nullable=False)  # ФИШИНГ / ПОДОЗРИТЕЛЬНЫЙ / БЕЗОПАСНЫЙ
    indicators  = db.Column(db.Text)
    created_at  = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id':          self.id,
            'url':         self.url,
            'risk_score':  self.risk_score,
            'verdict':     self.verdict,
            'created_at':  self.created_at.strftime('%H:%M:%S'),
        }
