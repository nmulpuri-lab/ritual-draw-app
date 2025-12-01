from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, date
from sqlalchemy import func
import pytz

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    timezone = db.Column(db.String(50), default='UTC')
    city = db.Column(db.String(100))  # For regional leaderboards
    country = db.Column(db.String(50), default='UK')  # UK or Ireland
    is_age_verified = db.Column(db.Boolean, default=False)
    date_of_birth = db.Column(db.Date)
    current_streak = db.Column(db.Integer, default=0)
    longest_streak = db.Column(db.Integer, default=0)
    last_draw_viewed_date = db.Column(db.Date)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'timezone': self.timezone,
            'city': self.city,
            'country': self.country,
            'is_age_verified': self.is_age_verified,
            'current_streak': self.current_streak,
            'longest_streak': self.longest_streak,
            'last_draw_viewed_date': self.last_draw_viewed_date.isoformat() if self.last_draw_viewed_date else None
        }

class Draw(db.Model):
    __tablename__ = 'draws'
    
    id = db.Column(db.Integer, primary_key=True)
    draw_date = db.Column(db.Date, unique=True, nullable=False, index=True)
    category = db.Column(db.String(50), nullable=False)
    item = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'draw_date': self.draw_date.isoformat(),
            'category': self.category,
            'item': self.item,
            'created_at': self.created_at.isoformat()
        }

class DrawCard(db.Model):
    __tablename__ = 'draw_cards'
    
    id = db.Column(db.Integer, primary_key=True)
    draw_date = db.Column(db.Date, nullable=False, index=True)
    category = db.Column(db.String(50), nullable=False)
    item = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'draw_date': self.draw_date.isoformat(),
            'category': self.category,
            'item': self.item,
            'created_at': self.created_at.isoformat()
        }

class Leaderboard(db.Model):
    __tablename__ = 'leaderboards'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    city = db.Column(db.String(100), nullable=False, index=True)
    country = db.Column(db.String(50), nullable=False, index=True)
    streak = db.Column(db.Integer, default=0, index=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = db.relationship('User', backref=db.backref('leaderboard_entries', lazy=True))
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'username': self.user.username if self.user else None,
            'city': self.city,
            'country': self.country,
            'streak': self.streak,
            'updated_at': self.updated_at.isoformat()
        }

class AdCreative(db.Model):
    __tablename__ = 'ad_creatives'
    
    id = db.Column(db.Integer, primary_key=True)
    ad_type = db.Column(db.String(20), nullable=False)  # 'safe' or 'gambling'
    title = db.Column(db.String(200), nullable=False)
    image_url = db.Column(db.String(500))
    click_url = db.Column(db.String(500), nullable=False)
    advertiser = db.Column(db.String(100))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'ad_type': self.ad_type,
            'title': self.title,
            'image_url': self.image_url,
            'click_url': self.click_url,
            'advertiser': self.advertiser,
            'is_active': self.is_active
        }

class Analytics(db.Model):
    __tablename__ = 'analytics'
    
    id = db.Column(db.Integer, primary_key=True)
    event_type = db.Column(db.String(50), nullable=False)  # 'age_gate_view', 'draw_play', 'ad_impression', 'ad_click'
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    draw_id = db.Column(db.Integer, db.ForeignKey('draws.id'), nullable=True)
    ad_id = db.Column(db.Integer, db.ForeignKey('ad_creatives.id'), nullable=True)
    event_metadata = db.Column(db.JSON)  # Additional event data
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    
    user = db.relationship('User', backref=db.backref('analytics_events', lazy=True))
    draw = db.relationship('Draw', backref=db.backref('analytics_events', lazy=True))
    ad = db.relationship('AdCreative', backref=db.backref('analytics_events', lazy=True))
    
    def to_dict(self):
        return {
            'id': self.id,
            'event_type': self.event_type,
            'user_id': self.user_id,
            'draw_id': self.draw_id,
            'ad_id': self.ad_id,
            'event_metadata': self.event_metadata,
            'created_at': self.created_at.isoformat()
        }

