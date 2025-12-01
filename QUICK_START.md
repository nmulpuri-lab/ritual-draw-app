# Quick Start Guide - Ritual Draw App

## ✅ Current Status

**Backend Server**: ✅ Running on http://localhost:5001

## 🚀 Starting the Application

### Option 1: Use the Startup Script (Easiest)

```bash
cd /Users/bhushanmulpuri/Downloads/ritual-draw-app
./START_APP.sh
```

### Option 2: Manual Start

#### Step 1: Start Backend (Already Running!)

The backend is currently running. If you need to restart it:

```bash
cd /Users/bhushanmulpuri/Downloads/ritual-draw-app/backend
source venv/bin/activate
python app.py
```

The backend will run on: **http://localhost:5001**

#### Step 2: Install Node.js (Required for Frontend)

If Node.js is not installed, choose one method:

**Method A: Homebrew (Recommended)**
```bash
# Install Homebrew first (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Then install Node.js
brew install node
```

**Method B: Direct Download**
1. Visit: https://nodejs.org/
2. Download the LTS version for macOS
3. Install the .pkg file

**Method C: Using nvm**
```bash
# Install nvm
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash

# Reload your shell
source ~/.zshrc

# Install Node.js LTS
nvm install --lts
nvm use --lts
```

#### Step 3: Install Frontend Dependencies

```bash
cd /Users/bhushanmulpuri/Downloads/ritual-draw-app/frontend
npm install
```

#### Step 4: Start Frontend

```bash
npm start
```

The frontend will open automatically at: **http://localhost:3000**

## 🎯 What You'll See

1. **Signup Page**: Create your account with username, email, password, and location
2. **Age Gate**: Verify your age (18+) to access all content
3. **Daily Draw**: View multiple cards showing today's rituals (Jersey Color, Chant, Pub Ritual)
4. **Leaderboard**: See regional rankings
5. **Profile**: View your stats and streaks

## 🔍 Verify Everything is Working

### Test Backend:
```bash
curl http://localhost:5001/api/health
```

Should return: `{"status": "healthy"}`

### Test Frontend:
Open browser to: http://localhost:3000

## 🛠️ Troubleshooting

### Backend not responding?
- Check if port 5001 is in use: `lsof -i :5001`
- Restart backend: Kill the process and run `python app.py` again

### Frontend won't start?
- Make sure Node.js is installed: `node --version`
- Make sure dependencies are installed: `cd frontend && npm install`
- Check for errors in the terminal

### Database issues?
- The database will auto-create tables on first run
- If you see errors, delete `backend/ritual_draw.db` and restart

## 📝 Notes

- Backend runs on port **5001**
- Frontend runs on port **3000**
- Database is SQLite at `backend/ritual_draw.db`
- The app creates the new `DrawCard` table automatically

## 🎉 You're All Set!

Once both servers are running, open http://localhost:3000 in your browser!

