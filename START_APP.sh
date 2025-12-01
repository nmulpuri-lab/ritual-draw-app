#!/bin/bash

# Ritual Draw App Startup Script

echo "🚀 Starting Ritual Draw Application..."
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if backend is running
echo "📡 Checking backend server..."
if curl -s http://localhost:5001/api/health > /dev/null; then
    echo -e "${GREEN}✅ Backend is already running on http://localhost:5001${NC}"
else
    echo -e "${YELLOW}⚠️  Backend not running. Starting backend...${NC}"
    cd "$(dirname "$0")/backend"
    source venv/bin/activate
    python app.py &
    sleep 3
    if curl -s http://localhost:5001/api/health > /dev/null; then
        echo -e "${GREEN}✅ Backend started successfully!${NC}"
    else
        echo -e "${YELLOW}⚠️  Backend might still be starting...${NC}"
    fi
fi

echo ""
echo "🌐 Setting up frontend..."

# Check for Node.js
if command -v node &> /dev/null; then
    echo -e "${GREEN}✅ Node.js is installed ($(node --version))${NC}"
    
    cd "$(dirname "$0")/frontend"
    
    # Check if node_modules exists
    if [ ! -d "node_modules" ]; then
        echo "📦 Installing frontend dependencies..."
        npm install
    else
        echo -e "${GREEN}✅ Frontend dependencies already installed${NC}"
    fi
    
    echo ""
    echo "🚀 Starting frontend server..."
    echo -e "${GREEN}Frontend will be available at: http://localhost:3000${NC}"
    echo ""
    npm start
    
else
    echo -e "${YELLOW}⚠️  Node.js is not installed.${NC}"
    echo ""
    echo "To install Node.js, choose one of these options:"
    echo ""
    echo "Option 1: Install via Homebrew (recommended)"
    echo "  1. Install Homebrew: /bin/bash -c \"\$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\""
    echo "  2. Install Node.js: brew install node"
    echo ""
    echo "Option 2: Download from nodejs.org"
    echo "  1. Visit: https://nodejs.org/"
    echo "  2. Download and install the LTS version"
    echo ""
    echo "Option 3: Use nvm (Node Version Manager)"
    echo "  1. Install nvm: curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash"
    echo "  2. Reload shell: source ~/.zshrc"
    echo "  3. Install Node: nvm install --lts"
    echo ""
    echo "After installing Node.js, run this script again."
    echo ""
    echo -e "${GREEN}✅ Backend is running at: http://localhost:5001${NC}"
    echo "You can test it with: curl http://localhost:5001/api/health"
fi

