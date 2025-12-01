import React, { useState } from 'react';
import './Profile.css';
import { API_BASE_URL } from '../config';

function Profile({ user, onUpdate }) {
  const [formData, setFormData] = useState({
    timezone: user?.timezone || Intl.DateTimeFormat().resolvedOptions().timeZone,
    city: user?.city || '',
    country: user?.country || 'UK',
    date_of_birth: user?.date_of_birth || ''
  });
  const [saving, setSaving] = useState(false);
  const [message, setMessage] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!user) return;

    try {
      setSaving(true);
      setMessage('');
      
      const updateData = { ...formData };
      if (updateData.date_of_birth) {
        updateData.date_of_birth = updateData.date_of_birth;
      }

      const response = await fetch(`${API_BASE_URL}/api/users/${user.id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(updateData)
      });

      const updatedUser = await response.json();
      setMessage('Profile updated successfully!');
      if (onUpdate) {
        onUpdate(user.id);
      }
    } catch (err) {
      setMessage('Error updating profile. Please try again.');
      console.error('Error updating profile:', err);
    } finally {
      setSaving(false);
    }
  };

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  if (!user) {
    return <div className="container"><div className="card">Loading...</div></div>;
  }

  return (
    <div className="container">
      <div className="card">
        <h2 className="profile-title">Your Profile</h2>
        
        <div className="profile-stats">
          <div className="stat-item">
            <div className="stat-value">{user.current_streak}</div>
            <div className="stat-label">Current Streak</div>
          </div>
          <div className="stat-item">
            <div className="stat-value">{user.longest_streak}</div>
            <div className="stat-label">Longest Streak</div>
          </div>
          <div className="stat-item">
            <div className="stat-value">{user.is_age_verified ? '✓' : '✗'}</div>
            <div className="stat-label">Age Verified</div>
          </div>
        </div>

        <form onSubmit={handleSubmit} className="profile-form">
          <div className="form-group">
            <label htmlFor="timezone">Timezone</label>
            <input
              type="text"
              id="timezone"
              name="timezone"
              value={formData.timezone}
              onChange={handleChange}
              className="form-input"
            />
          </div>

          <div className="form-group">
            <label htmlFor="city">City</label>
            <input
              type="text"
              id="city"
              name="city"
              value={formData.city}
              onChange={handleChange}
              placeholder="e.g., Dublin, Manchester, Cardiff"
              className="form-input"
            />
          </div>

          <div className="form-group">
            <label htmlFor="country">Country</label>
            <select
              id="country"
              name="country"
              value={formData.country}
              onChange={handleChange}
              className="form-select"
            >
              <option value="UK">UK</option>
              <option value="Ireland">Ireland</option>
            </select>
          </div>

          <div className="form-group">
            <label htmlFor="date_of_birth">Date of Birth</label>
            <input
              type="date"
              id="date_of_birth"
              name="date_of_birth"
              value={formData.date_of_birth}
              onChange={handleChange}
              className="form-input"
            />
          </div>

          {message && (
            <div className={`message ${message.includes('Error') ? 'error' : 'success'}`}>
              {message}
            </div>
          )}

          <button type="submit" className="submit-btn" disabled={saving}>
            {saving ? 'Saving...' : 'Save Changes'}
          </button>
        </form>
      </div>
    </div>
  );
}

export default Profile;

