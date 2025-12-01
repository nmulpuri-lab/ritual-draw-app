import React, { useState, useEffect } from 'react';
import './DailyDraw.css';
import AdSlot from './AdSlot';
import { API_BASE_URL } from '../config';

function DailyDraw({ user }) {
  const [draw, setDraw] = useState(null);
  const [cards, setCards] = useState([]);
  const [streak, setStreak] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [ads, setAds] = useState([]);

  useEffect(() => {
    if (user) {
      fetchDraw();
      fetchAds();
    }
  }, [user]);

  const fetchDraw = async () => {
    try {
      setLoading(true);
      const response = await fetch(`${API_BASE_URL}/api/users/${user.id}/draw`);
      const data = await response.json();
      setDraw(data.draw);
      setCards(data.cards || []);
      setStreak(data.user_streak);
      setError(null);
    } catch (err) {
      setError('Failed to load draw. Please try again.');
      console.error('Error fetching draw:', err);
    } finally {
      setLoading(false);
    }
  };

  const fetchAds = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/users/${user.id}/ads`);
      const data = await response.json();
      setAds(data.ads || []);
    } catch (err) {
      console.error('Error fetching ads:', err);
    }
  };

  if (loading) {
    return (
      <div className="container">
        <div className="card">
          <div className="loading">Loading today's draw...</div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="container">
        <div className="card">
          <div className="error">{error}</div>
          <button onClick={fetchDraw} className="retry-btn">Retry</button>
        </div>
      </div>
    );
  }

  return (
    <div className="container">
      <div className="draw-header">
        <div className="streak-badge">
          🔥 {streak} Day Streak
        </div>
        <h2 className="draw-title">Today's Ritual</h2>
        <div className="draw-date">
          {draw && new Date(draw.draw_date).toLocaleDateString('en-GB', {
            weekday: 'long',
            year: 'numeric',
            month: 'long',
            day: 'numeric'
          })}
        </div>
      </div>

      <div className="cards-grid">
        {cards.map((card, index) => (
          <div key={card.id || index} className="draw-card">
            <div className="draw-category">{card.category}</div>
            <div className="draw-item">{card.item}</div>
          </div>
        ))}
      </div>

      <div className="draw-footer">
        <p className="draw-message">
          Unlock your daily ritual at 9:00 AM local time!
        </p>
      </div>

      <AdSlot ads={ads} user={user} position="main" />
    </div>
  );
}

export default DailyDraw;

