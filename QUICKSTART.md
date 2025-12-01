# Quick Start Guide

## Prerequisites

- Python 3.8+ installed
- Node.js 14+ and npm installed

## Step 1: Backend Setup

```bash
cd backend

# Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

The backend will start on `http://localhost:5000`

## Step 2: Frontend Setup

Open a new terminal:

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

The frontend will start on `http://localhost:3000`

## Step 3: Seed Sample Data (Optional)

In the backend directory:

```bash
python seed_data.py
```

This creates sample users and ads for testing.

## Step 4: Access the Application

Open your browser and navigate to `http://localhost:3000`

## Testing the Application

1. **First Visit**: You'll see the age gate. You can verify your age or skip.
2. **Daily Draw**: View today's ritual draw (unlocks at 9 AM local time)
3. **Leaderboard**: Check regional leaderboards
4. **Profile**: Update your timezone, city, and country

## API Testing

You can test the API directly using curl or Postman:

```bash
# Create a user
curl -X POST http://localhost:5000/api/users \
  -H "Content-Type: application/json" \
  -d '{"username":"test_user","email":"test@example.com","timezone":"Europe/London","city":"London","country":"UK"}'

# Get user's draw
curl http://localhost:5000/api/users/1/draw

# Get leaderboard
curl http://localhost:5000/api/leaderboard?country=UK
```

## Troubleshooting

### Backend Issues

- **Port already in use**: Change the port in `app.py` (last line)
- **Database errors**: Delete `ritual_draw.db` and restart the app
- **Import errors**: Make sure you're running from the backend directory

### Frontend Issues

- **API connection errors**: Check that the backend is running and `REACT_APP_API_URL` is set correctly
- **Module not found**: Run `npm install` again

## Production Deployment

For production:

1. Set `FLASK_ENV=production` in backend
2. Use a production database (PostgreSQL recommended)
3. Build the frontend: `npm run build`
4. Serve the frontend build folder with a web server (nginx, Apache, etc.)
5. Use a production WSGI server for Flask (gunicorn, uWSGI)

