import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate, Link } from 'react-router-dom';
import './App.css';
import DailyDraw from './components/DailyDraw';
import Leaderboard from './components/Leaderboard';
import Profile from './components/Profile';
import AgeGate from './components/AgeGate';
import Signup from './components/Signup';
import AdSlot from './components/AdSlot';
import { API_BASE_URL } from './config';

function App() {
  const [user, setUser] = useState(null);
  const [showAgeGate, setShowAgeGate] = useState(false);
  const [showSignup, setShowSignup] = useState(false);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Check for existing user in localStorage
    const storedUserId = localStorage.getItem('userId');
    if (storedUserId) {
      fetchUser(storedUserId);
    } else {
      // Show signup page if no user exists
      setShowSignup(true);
      setLoading(false);
    }
  }, []);

  const handleSignup = async (formData) => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/users`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          username: formData.username,
          email: formData.email,
          timezone: formData.timezone,
          city: formData.city,
          country: formData.country
        })
      });
      
      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'Signup failed');
      }
      
      const userData = await response.json();
      localStorage.setItem('userId', userData.id);
      setUser(userData);
      setShowSignup(false);
      setShowAgeGate(!userData.is_age_verified);
    } catch (error) {
      console.error('Error creating user:', error);
      throw error;
    }
  };

  const createNewUser = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/users`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          username: `User_${Date.now()}`,
          email: `user_${Date.now()}@example.com`,
          timezone: Intl.DateTimeFormat().resolvedOptions().timeZone,
          country: 'UK'
        })
      });
      const userData = await response.json();
      localStorage.setItem('userId', userData.id);
      setUser(userData);
      setShowAgeGate(!userData.is_age_verified);
      setLoading(false);
    } catch (error) {
      console.error('Error creating user:', error);
      setLoading(false);
    }
  };

  const fetchUser = async (userId) => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/users/${userId}`);
      const userData = await response.json();
      setUser(userData);
      setShowAgeGate(!userData.is_age_verified);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching user:', error);
      setLoading(false);
    }
  };

  const handleAgeVerification = async (isVerified, dateOfBirth) => {
    if (!user) return;
    
    try {
      const response = await fetch(`${API_BASE_URL}/api/users/${user.id}/age-verify`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          is_age_verified: isVerified,
          date_of_birth: dateOfBirth
        })
      });
      const updatedUser = await response.json();
      setUser(updatedUser);
      setShowAgeGate(false);
    } catch (error) {
      console.error('Error verifying age:', error);
    }
  };

  if (loading) {
    return (
      <div className="loading-container">
        <div className="spinner"></div>
        <p>Loading...</p>
      </div>
    );
  }

  if (showSignup) {
    return <Signup onSignup={handleSignup} />;
  }

  if (showAgeGate) {
    return <AgeGate onVerify={handleAgeVerification} />;
  }

  return (
    <Router>
      <div className="App">
        <nav className="navbar">
          <h1 className="logo">⚽ Daily Ritual Draw</h1>
          <div className="nav-links">
            <Link to="/">Draw</Link>
            <Link to="/leaderboard">Leaderboard</Link>
            <Link to="/profile">Profile</Link>
          </div>
        </nav>

        <Routes>
          <Route path="/" element={<DailyDraw user={user} />} />
          <Route path="/leaderboard" element={<Leaderboard user={user} />} />
          <Route path="/profile" element={<Profile user={user} onUpdate={fetchUser} />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;

