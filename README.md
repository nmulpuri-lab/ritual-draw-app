# Daily Ritual Draw - UK/Ireland Sports Fans

A web application that delivers a daily ritual draw for UK/Ireland sports fans. Each day at 00:00 UTC, the backend randomly selects one of three ritual categories and displays it to users at 9:00 AM local time.

## Features

- **Daily Ritual Draw**: Random selection from "Jersey Color", "Chant", or "Pub Ritual" categories
- **Timezone-Aware Unlocking**: Draws unlock at 9:00 AM local time for each user
- **Streak Tracking**: Tracks consecutive days of viewing draws
- **Regional Leaderboards**: City and country-based leaderboards
- **Age Gating**: Soft age verification for 18+ content
- **Dual Ad Streams**: Safe ads for all users, gambling ads for 18+ verified users in UK/Ireland
- **Analytics**: Comprehensive logging of user interactions

## Project Structure

```
ritual-draw-app/
├── backend/
│   ├── models.py              # Database models
│   ├── app.py                 # Flask application and API routes
│   ├── requirements.txt       # Python dependencies
│   └── services/
│       ├── draw_engine.py     # Daily draw generation logic
│       ├── streak_tracker.py  # Streak tracking and leaderboards
│       ├── ad_decision_service.py  # Ad serving logic
│       └── analytics_logger.py    # Analytics event logging
└── frontend/
    ├── src/
    │   ├── App.js             # Main React application
    │   ├── components/
    │   │   ├── DailyDraw.js   # Daily draw display
    │   │   ├── Leaderboard.js # Regional leaderboard
    │   │   ├── Profile.js      # User profile management
    │   │   ├── AgeGate.js     # Age verification screen
    │   │   └── AdSlot.js      # Ad display component
    │   └── config.js          # API configuration
    └── package.json           # Node.js dependencies
```

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the Flask application:
```bash
python app.py
```

The backend will start on `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

The frontend will start on `http://localhost:3000`

### Environment Variables

Create a `.env` file in the backend directory (optional):
```
DATABASE_URL=sqlite:///ritual_draw.db
FLASK_ENV=development
```

For the frontend, create a `.env` file:
```
REACT_APP_API_URL=http://localhost:5000
```

## API Endpoints

### User Management
- `POST /api/users` - Create a new user
- `GET /api/users/<id>` - Get user by ID
- `PUT /api/users/<id>` - Update user information
- `POST /api/users/<id>/age-verify` - Verify user age

### Draws
- `GET /api/users/<id>/draw` - Get today's draw for a user

### Leaderboards
- `GET /api/leaderboard?city=<city>&country=<country>` - Get regional leaderboard

### Ads
- `GET /api/users/<id>/ads` - Get ads for a user
- `POST /api/ads/<id>/impression` - Log ad impression
- `POST /api/ads/<id>/click` - Log ad click

### Admin
- `POST /api/admin/draws` - Manually create a draw
- `POST /api/admin/ads` - Create an ad creative
- `GET /api/admin/analytics` - Get analytics data

## Daily Draw Schedule

The application automatically generates a new draw every day at 00:00 UTC using APScheduler. The draw is stored in the database with a UTC date key.

## Draw Content

### Jersey Color
- Red
- Blue
- Green
- White

### Chant
- You'll Never Walk Alone
- Blue Moon
- Swing Low
- Come On You Boys in Green

### Pub Ritual
- First Pint
- Lucky Seat
- Pre-Match Toast
- Last Round Cheers

## Age Gating

Users are presented with an age gate on first visit. They can:
- Verify age (18+) to access gambling ads
- Skip verification to see only safe ads

Gambling ads are only shown to:
- Users who are age verified (18+)
- Users located in UK or Ireland

## Compliance

Gambling ads include:
- "18+ Only" badge
- "Play Responsibly" message
- Disclaimer footer with BeGambleAware.org reference

## Database Models

- **User**: User accounts with timezone, location, and streak data
- **Draw**: Daily draws with category and item
- **Leaderboard**: Regional leaderboard entries
- **AdCreative**: Ad creatives with type (safe/gambling)
- **Analytics**: Event logging for analytics

## Technologies Used

### Backend
- Flask - Web framework
- SQLAlchemy - ORM
- APScheduler - Task scheduling
- pytz - Timezone handling

### Frontend
- React - UI framework
- React Router - Navigation
- Axios - HTTP client

## License

This project is provided as-is for demonstration purposes.

