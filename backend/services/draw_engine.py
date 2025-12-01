import sys
import os
# Add parent directory to path for imports
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)
from models import db, Draw, DrawCard
from datetime import datetime, date, timedelta
import random
import pytz

# Draw content definitions
DRAW_CONTENT = {
    "Jersey Color": ["Red", "Blue", "Green", "White"],
    "Chant": [
        "You'll Never Walk Alone",
        "Blue Moon",
        "Swing Low",
        "Come On You Boys in Green"
    ],
    "Pub Ritual": [
        "First Pint",
        "Lucky Seat",
        "Pre-Match Toast",
        "Last Round Cheers"
    ]
}

def generate_daily_draw(draw_date=None):
    """
    Generate a daily draw for the specified date (or today if not specified).
    Creates multiple cards (one for each category) and returns the main Draw object.
    """
    if draw_date is None:
        draw_date = date.today()
    
    # Check if draw already exists for this date
    existing_draw = Draw.query.filter_by(draw_date=draw_date).first()
    if existing_draw:
        return existing_draw
    
    # Generate cards for all categories
    cards = []
    for category in DRAW_CONTENT.keys():
        # Randomly select an item from the category
        item = random.choice(DRAW_CONTENT[category])
        
        # Create a draw card
        card = DrawCard(
            draw_date=draw_date,
            category=category,
            item=item
        )
        db.session.add(card)
        cards.append(card)
    
    # Create main draw (use first category as primary for backward compatibility)
    draw = Draw(
        draw_date=draw_date,
        category=cards[0].category,
        item=cards[0].item
    )
    
    db.session.add(draw)
    db.session.commit()
    
    return draw

def get_draw_for_date(draw_date):
    """
    Get the draw for a specific date, creating it if it doesn't exist.
    """
    draw = Draw.query.filter_by(draw_date=draw_date).first()
    if not draw:
        draw = generate_daily_draw(draw_date)
    return draw

def get_draw_for_user(user, target_date=None):
    """
    Get the draw for a user based on their timezone.
    Unlocks at 9:00 AM local time.
    Returns the main Draw object.
    """
    if target_date is None:
        target_date = date.today()
    
    # Get user's timezone
    user_tz = pytz.timezone(user.timezone)
    utc_now = datetime.now(pytz.utc)
    user_now = utc_now.astimezone(user_tz)
    
    # Check if it's past 9:00 AM local time
    unlock_time = user_now.replace(hour=9, minute=0, second=0, microsecond=0)
    
    # If it's before 9 AM, show yesterday's draw
    if user_now < unlock_time:
        target_date = (datetime.now() - timedelta(days=1)).date()
    
    return get_draw_for_date(target_date)

def get_draw_cards_for_date(draw_date):
    """
    Get all draw cards for a specific date.
    Returns a list of DrawCard objects.
    If no cards exist but a draw exists, create cards for backward compatibility.
    """
    cards = DrawCard.query.filter_by(draw_date=draw_date).all()
    
    # If no cards exist, check if a draw exists (for backward compatibility)
    if not cards:
        existing_draw = Draw.query.filter_by(draw_date=draw_date).first()
        if existing_draw:
            # Create cards for all categories, using the existing draw's category/item as one
            for category in DRAW_CONTENT.keys():
                if category == existing_draw.category:
                    item = existing_draw.item
                else:
                    item = random.choice(DRAW_CONTENT[category])
                
                card = DrawCard(
                    draw_date=draw_date,
                    category=category,
                    item=item
                )
                db.session.add(card)
            db.session.commit()
            cards = DrawCard.query.filter_by(draw_date=draw_date).all()
        else:
            # No draw exists, generate it (which will create cards)
            generate_daily_draw(draw_date)
            cards = DrawCard.query.filter_by(draw_date=draw_date).all()
    
    return cards

