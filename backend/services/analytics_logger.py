import sys
import os
# Add parent directory to path for imports
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)
from models import db, Analytics
from datetime import datetime

def log_event(event_type, user_id=None, draw_id=None, ad_id=None, metadata=None):
    """
    Log an analytics event.
    """
    event = Analytics(
        event_type=event_type,
        user_id=user_id,
        draw_id=draw_id,
        ad_id=ad_id,
        event_metadata=metadata or {}
    )
    
    db.session.add(event)
    db.session.commit()
    
    return event

def log_age_gate_view(user_id=None):
    """Log when age gate is viewed."""
    return log_event('age_gate_view', user_id=user_id)

def log_draw_play(user_id, draw_id):
    """Log when a user views/plays a draw."""
    return log_event('draw_play', user_id=user_id, draw_id=draw_id)

def log_ad_impression(user_id, ad_id, ad_type):
    """Log when an ad is shown."""
    return log_event('ad_impression', user_id=user_id, ad_id=ad_id, 
                    metadata={'ad_type': ad_type})

def log_ad_click(user_id, ad_id, ad_type):
    """Log when an ad is clicked."""
    return log_event('ad_click', user_id=user_id, ad_id=ad_id,
                    metadata={'ad_type': ad_type})

