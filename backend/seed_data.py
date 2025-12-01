"""
Script to seed initial data for testing and development.
Run this after setting up the database.
"""
from app import app
from models import db, User, AdCreative
from datetime import date, timedelta

def seed_data():
    with app.app_context():
        # Create sample users
        users = [
            User(
                username='dublin_fan',
                email='dublin@example.com',
                timezone='Europe/Dublin',
                city='Dublin',
                country='Ireland',
                is_age_verified=True,
                date_of_birth=date(1990, 1, 1)
            ),
            User(
                username='manchester_fan',
                email='manchester@example.com',
                timezone='Europe/London',
                city='Manchester',
                country='UK',
                is_age_verified=True,
                date_of_birth=date(1985, 5, 15)
            ),
            User(
                username='cardiff_fan',
                email='cardiff@example.com',
                timezone='Europe/London',
                city='Cardiff',
                country='UK',
                is_age_verified=False
            )
        ]
        
        for user in users:
            existing = User.query.filter_by(username=user.username).first()
            if not existing:
                db.session.add(user)
        
        # Create sample ads
        ads = [
            AdCreative(
                ad_type='safe',
                title='Sports Equipment Sale',
                image_url='https://via.placeholder.com/300x200?text=Sports+Equipment',
                click_url='https://example.com/sports',
                advertiser='Sports Store',
                is_active=True
            ),
            AdCreative(
                ad_type='safe',
                title='Match Day Merchandise',
                image_url='https://via.placeholder.com/300x200?text=Merchandise',
                click_url='https://example.com/merch',
                advertiser='Fan Shop',
                is_active=True
            ),
            AdCreative(
                ad_type='gambling',
                title='Bet on Your Team',
                image_url='https://via.placeholder.com/300x200?text=Betting+18%2B',
                click_url='https://example.com/betting',
                advertiser='Betting Company',
                is_active=True
            ),
            AdCreative(
                ad_type='gambling',
                title='Live Sports Betting',
                image_url='https://via.placeholder.com/300x200?text=Live+Betting+18%2B',
                click_url='https://example.com/live-betting',
                advertiser='Sportsbook',
                is_active=True
            )
        ]
        
        for ad in ads:
            existing = AdCreative.query.filter_by(title=ad.title).first()
            if not existing:
                db.session.add(ad)
        
        db.session.commit()
        print("Seed data created successfully!")
        print(f"Created {len(users)} users and {len(ads)} ads")

if __name__ == '__main__':
    seed_data()

