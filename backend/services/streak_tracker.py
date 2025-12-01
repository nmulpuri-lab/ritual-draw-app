import sys
import os
# Add parent directory to path for imports
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)
from models import db, User, Leaderboard
from datetime import date, timedelta
import pytz

def update_user_streak(user, draw_date):
    """
    Update user's streak based on viewing a draw.
    Increments if consecutive, resets if missed a day.
    """
    today = date.today()
    
    # Check if this is the first time viewing
    if user.last_draw_viewed_date is None:
        user.current_streak = 1
        user.last_draw_viewed_date = draw_date
    else:
        # Calculate days difference
        days_diff = (draw_date - user.last_draw_viewed_date).days
        
        if days_diff == 0:
            # Same day, don't update streak
            pass
        elif days_diff == 1:
            # Consecutive day, increment streak
            user.current_streak += 1
            user.last_draw_viewed_date = draw_date
        else:
            # Missed day(s), reset streak
            user.current_streak = 1
            user.last_draw_viewed_date = draw_date
    
    # Update longest streak if current is higher
    if user.current_streak > user.longest_streak:
        user.longest_streak = user.current_streak
    
    db.session.commit()
    
    # Update leaderboard
    update_leaderboard(user)
    
    return user.current_streak

def update_leaderboard(user):
    """
    Update or create leaderboard entry for user.
    """
    if not user.city:
        return
    
    leaderboard_entry = Leaderboard.query.filter_by(
        user_id=user.id,
        city=user.city,
        country=user.country
    ).first()
    
    if leaderboard_entry:
        leaderboard_entry.streak = user.current_streak
    else:
        leaderboard_entry = Leaderboard(
            user_id=user.id,
            city=user.city,
            country=user.country,
            streak=user.current_streak
        )
        db.session.add(leaderboard_entry)
    
    db.session.commit()

def get_regional_leaderboard(city=None, country=None, limit=100):
    """
    Get regional leaderboard entries.
    """
    query = Leaderboard.query
    
    if city:
        query = query.filter_by(city=city)
    if country:
        query = query.filter_by(country=country)
    
    entries = query.order_by(Leaderboard.streak.desc(), Leaderboard.updated_at.desc()).limit(limit).all()
    
    return [entry.to_dict() for entry in entries]

