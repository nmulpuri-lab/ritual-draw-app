# Launch the Application

## ✅ Application is Ready!

I've created a standalone HTML version that runs directly in your browser - no Node.js needed!

## How to Access

### Option 1: Simple HTTP Server (Already Running!)
The app is already running on: **http://localhost:8000**

Just open your browser and go to:
```
http://localhost:8000/frontend/index.html
```

### Option 2: Open Directly
You can also open the file directly:
1. Navigate to: `/Users/bhushanmulpuri/Downloads/ritual-draw-app/frontend/`
2. Double-click `index.html`
3. Or right-click and "Open with" your browser

## What's Running

1. **Backend Server**: http://localhost:5001 ✅
2. **Frontend Server**: http://localhost:8000 ✅
3. **Main App**: http://localhost:8000/frontend/index.html

## Quick Start

1. **Open your browser**
2. **Go to**: http://localhost:8000/frontend/index.html
3. **First visit**: You'll see the age gate
   - Verify your age (18+) to see gambling ads
   - Or skip to see safe content only
4. **View your daily draw**: See today's ritual!
5. **Check leaderboard**: See regional rankings
6. **View profile**: See your stats

## Features You'll See

- ✅ Daily ritual draw (unlocks at 9 AM local time)
- ✅ Streak tracking
- ✅ Regional leaderboard
- ✅ Age verification
- ✅ Ad display (with compliance overlays for gambling ads)
- ✅ Mobile-responsive design

## Troubleshooting

### If the page doesn't load:
1. Make sure backend is running: `curl http://localhost:5001/api/health`
2. Check the browser console for errors (F12)
3. Make sure both servers are running

### To restart servers:

**Backend:**
```bash
cd backend
source venv/bin/activate
python app.py
```

**Frontend (HTTP server):**
```bash
cd ritual-draw-app
python3 -m http.server 8000
```

## Enjoy! ⚽

The app is fully functional and ready to use!

