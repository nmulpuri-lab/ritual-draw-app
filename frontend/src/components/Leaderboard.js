import React, { useState, useEffect } from 'react';
import './Leaderboard.css';
import { API_BASE_URL } from '../config';

function Leaderboard({ user }) {
  const [leaderboard, setLeaderboard] = useState([]);
  const [filterCity, setFilterCity] = useState(user?.city || '');
  const [filterCountry, setFilterCountry] = useState(user?.country || '');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchLeaderboard();
  }, [filterCity, filterCountry]);

  const fetchLeaderboard = async () => {
    try {
      setLoading(true);
      const params = new URLSearchParams();
      if (filterCity) params.append('city', filterCity);
      if (filterCountry) params.append('country', filterCountry);
      
      const response = await fetch(`${API_BASE_URL}/api/leaderboard?${params}`);
      const data = await response.json();
      setLeaderboard(data.leaderboard || []);
    } catch (err) {
      console.error('Error fetching leaderboard:', err);
    } finally {
      setLoading(false);
    }
  };

  const getRankEmoji = (rank) => {
    if (rank === 0) return '🥇';
    if (rank === 1) return '🥈';
    if (rank === 2) return '🥉';
    return `#${rank + 1}`;
  };

  return (
    <div className="container">
      <div className="card">
        <h2 className="leaderboard-title">Regional Leaderboard</h2>
        
        <div className="filters">
          <input
            type="text"
            placeholder="Filter by city"
            value={filterCity}
            onChange={(e) => setFilterCity(e.target.value)}
            className="filter-input"
          />
          <select
            value={filterCountry}
            onChange={(e) => setFilterCountry(e.target.value)}
            className="filter-select"
          >
            <option value="">All Countries</option>
            <option value="UK">UK</option>
            <option value="Ireland">Ireland</option>
          </select>
        </div>

        {loading ? (
          <div className="loading">Loading leaderboard...</div>
        ) : leaderboard.length === 0 ? (
          <div className="no-results">No entries found. Be the first!</div>
        ) : (
          <div className="leaderboard-list">
            {leaderboard.map((entry, index) => (
              <div
                key={entry.id}
                className={`leaderboard-item ${entry.user_id === user?.id ? 'current-user' : ''}`}
              >
                <div className="rank">{getRankEmoji(index)}</div>
                <div className="user-info">
                  <div className="username">{entry.username || `User ${entry.user_id}`}</div>
                  <div className="location">{entry.city}, {entry.country}</div>
                </div>
                <div className="streak">
                  🔥 {entry.streak} {entry.streak === 1 ? 'day' : 'days'}
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

export default Leaderboard;

