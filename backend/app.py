from flask import Flask, request, jsonify
from flask_cors import CORS
from models import db, User, Draw, DrawCard, Leaderboard, AdCreative, Analytics
import sys
import os

# Add services directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'services'))

from draw_engine import get_draw_for_user, generate_daily_draw, get_draw_cards_for_date
from streak_tracker import update_user_streak, get_regional_leaderboard
from ad_decision_service import get_ads_for_user, is_user_eligible_for_gambling_ads
from analytics_logger import (
    log_age_gate_view, log_draw_play, log_ad_impression, log_ad_click
)
from datetime import date, datetime
from apscheduler.schedulers.background import BackgroundScheduler
import pytz
import os

app = Flask(__name__)
CORS(app)

# Database configuration
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL') or \
    f'sqlite:///{os.path.join(basedir, "ritual_draw.db")}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Initialize scheduler for daily draws
scheduler = BackgroundScheduler(timezone=pytz.UTC)

def generate_today_draw():
    """Generate today's draw at 00:00 UTC."""
    with app.app_context():
        generate_daily_draw(date.today())
        print(f"Generated daily draw for {date.today()}")

# Schedule daily draw generation at 00:00 UTC
scheduler.add_job(
    func=generate_today_draw,
    trigger="cron",
    hour=0,
    minute=0,
    timezone=pytz.UTC
)

scheduler.start()

# Create tables
with app.app_context():
    db.create_all()
    # Generate today's draw if it doesn't exist
    generate_daily_draw(date.today())

# API Routes

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy'})

@app.route('/api/users', methods=['POST'])
def create_user():
    """Create a new user."""
    data = request.json
    user = User(
        username=data.get('username'),
        email=data.get('email'),
        timezone=data.get('timezone', 'UTC'),
        city=data.get('city'),
        country=data.get('country', 'UK')
    )
    db.session.add(user)
    db.session.commit()
    return jsonify(user.to_dict()), 201

@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Get user by ID."""
    user = User.query.get_or_404(user_id)
    return jsonify(user.to_dict())

@app.route('/api/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """Update user information."""
    user = User.query.get_or_404(user_id)
    data = request.json
    
    if 'timezone' in data:
        user.timezone = data['timezone']
    if 'city' in data:
        user.city = data['city']
    if 'country' in data:
        user.country = data['country']
    if 'date_of_birth' in data:
        user.date_of_birth = datetime.strptime(data['date_of_birth'], '%Y-%m-%d').date()
    if 'is_age_verified' in data:
        user.is_age_verified = data['is_age_verified']
    
    db.session.commit()
    return jsonify(user.to_dict())

@app.route('/api/users/<int:user_id>/age-verify', methods=['POST'])
def verify_age(user_id):
    """Verify user age and log the event."""
    user = User.query.get_or_404(user_id)
    data = request.json
    
    user.is_age_verified = data.get('is_age_verified', False)
    if 'date_of_birth' in data:
        user.date_of_birth = datetime.strptime(data['date_of_birth'], '%Y-%m-%d').date()
    
    db.session.commit()
    
    # Log age gate view
    log_age_gate_view(user_id=user_id)
    
    return jsonify(user.to_dict())

@app.route('/api/users/<int:user_id>/draw', methods=['GET'])
def get_user_draw(user_id):
    """Get today's draw for a user (unlocked at 9 AM local time)."""
    user = User.query.get_or_404(user_id)
    draw = get_draw_for_user(user)
    
    # Get all cards for this draw date
    cards = get_draw_cards_for_date(draw.draw_date)
    
    # Update streak
    update_user_streak(user, draw.draw_date)
    
    # Log draw play
    log_draw_play(user_id, draw.id)
    
    return jsonify({
        'draw': draw.to_dict(),
        'cards': [card.to_dict() for card in cards],
        'user_streak': user.current_streak
    })

@app.route('/api/leaderboard', methods=['GET'])
def get_leaderboard():
    """Get regional leaderboard."""
    city = request.args.get('city')
    country = request.args.get('country')
    limit = int(request.args.get('limit', 100))
    
    entries = get_regional_leaderboard(city=city, country=country, limit=limit)
    return jsonify({'leaderboard': entries})

@app.route('/api/users/<int:user_id>/ads', methods=['GET'])
def get_user_ads(user_id):
    """Get ads for a user."""
    user = User.query.get_or_404(user_id)
    ads = get_ads_for_user(user)
    return jsonify({'ads': ads})

@app.route('/api/ads/<int:ad_id>/impression', methods=['POST'])
def log_ad_impression_endpoint(ad_id):
    """Log an ad impression."""
    user_id = request.json.get('user_id')
    ad = AdCreative.query.get_or_404(ad_id)
    log_ad_impression(user_id, ad_id, ad.ad_type)
    return jsonify({'status': 'logged'})

@app.route('/api/ads/<int:ad_id>/click', methods=['POST'])
def log_ad_click_endpoint(ad_id):
    """Log an ad click."""
    user_id = request.json.get('user_id')
    ad = AdCreative.query.get_or_404(ad_id)
    log_ad_click(user_id, ad_id, ad.ad_type)
    return jsonify({'status': 'logged'})

@app.route('/api/admin/draws', methods=['POST'])
def create_draw():
    """Admin endpoint to manually create a draw."""
    data = request.json
    draw_date = datetime.strptime(data.get('draw_date'), '%Y-%m-%d').date()
    draw = generate_daily_draw(draw_date)
    return jsonify(draw.to_dict()), 201

@app.route('/api/admin/ads', methods=['POST'])
def create_ad():
    """Admin endpoint to create an ad creative."""
    data = request.json
    ad = AdCreative(
        ad_type=data.get('ad_type'),
        title=data.get('title'),
        image_url=data.get('image_url'),
        click_url=data.get('click_url'),
        advertiser=data.get('advertiser'),
        is_active=data.get('is_active', True)
    )
    db.session.add(ad)
    db.session.commit()
    return jsonify(ad.to_dict()), 201

@app.route('/api/admin/analytics', methods=['GET'])
def get_analytics():
    """Get analytics data."""
    event_type = request.args.get('event_type')
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    
    query = Analytics.query
    
    if event_type:
        query = query.filter_by(event_type=event_type)
    if start_date:
        start = datetime.strptime(start_date, '%Y-%m-%d')
        query = query.filter(Analytics.created_at >= start)
    if end_date:
        end = datetime.strptime(end_date, '%Y-%m-%d')
        query = query.filter(Analytics.created_at <= end)
    
    events = query.order_by(Analytics.created_at.desc()).limit(1000).all()
    return jsonify({'events': [e.to_dict() for e in events]})

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not Found', 'message': 'The requested URL was not found on the server.'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal Server Error', 'message': 'An error occurred on the server.'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5001)
    print("App is running on port 5001")

