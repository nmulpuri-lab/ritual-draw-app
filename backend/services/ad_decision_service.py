import sys
import os
# Add parent directory to path for imports
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)
from models import db, AdCreative, User
from datetime import date, datetime
import random

def get_ads_for_user(user, ad_slot='main'):
    """
    Get appropriate ads for a user based on their age verification status.
    Returns safe ads for all users, gambling ads only for 18+ verified users.
    """
    # Always get safe ads
    safe_ads = AdCreative.query.filter_by(
        ad_type='safe',
        is_active=True
    ).all()
    
    ads_to_serve = []
    
    # Add safe ads
    if safe_ads:
        ads_to_serve.extend([ad.to_dict() for ad in safe_ads])
    
    # Add gambling ads only if user is age verified and in UK/Ireland
    if user.is_age_verified and user.country in ['UK', 'Ireland']:
        gambling_ads = AdCreative.query.filter_by(
            ad_type='gambling',
            is_active=True
        ).all()
        
        if gambling_ads:
            ads_to_serve.extend([ad.to_dict() for ad in gambling_ads])
    
    # Randomize and return
    random.shuffle(ads_to_serve)
    
    return ads_to_serve

def is_user_eligible_for_gambling_ads(user):
    """
    Check if user is eligible for gambling ads.
    """
    if not user.is_age_verified:
        return False
    
    if user.country not in ['UK', 'Ireland']:
        return False
    
    if user.date_of_birth:
        today = date.today()
        age = today.year - user.date_of_birth.year - (
            (today.month, today.day) < (user.date_of_birth.month, user.date_of_birth.day)
        )
        return age >= 18
    
    return False

