import React, { useState } from 'react';
import './AgeGate.css';

function AgeGate({ onVerify }) {
  const [isVerified, setIsVerified] = useState(false);
  const [dateOfBirth, setDateOfBirth] = useState('');
  const [error, setError] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    
    if (!isVerified) {
      setError('Please confirm you are 18 or older');
      return;
    }

    if (!dateOfBirth) {
      setError('Please enter your date of birth');
      return;
    }

    // Calculate age
    const today = new Date();
    const birthDate = new Date(dateOfBirth);
    let age = today.getFullYear() - birthDate.getFullYear();
    const monthDiff = today.getMonth() - birthDate.getMonth();
    if (monthDiff < 0 || (monthDiff === 0 && today.getDate() < birthDate.getDate())) {
      age--;
    }

    if (age < 18) {
      setError('You must be 18 or older to access gambling content');
      return;
    }

    setError('');
    onVerify(true, dateOfBirth);
  };

  const handleSkip = () => {
    onVerify(false, null);
  };

  return (
    <div className="age-gate-container">
      <div className="age-gate-card">
        <div className="age-gate-header">
          <h2>Age Verification</h2>
          <p>Please verify your age to access all content</p>
        </div>

        <form onSubmit={handleSubmit} className="age-gate-form">
          <div className="checkbox-group">
            <label className="checkbox-label">
              <input
                type="checkbox"
                checked={isVerified}
                onChange={(e) => setIsVerified(e.target.checked)}
                className="checkbox-input"
              />
              <span>I confirm that I am 18 years of age or older</span>
            </label>
          </div>

          <div className="form-group">
            <label htmlFor="dob">Date of Birth</label>
            <input
              type="date"
              id="dob"
              value={dateOfBirth}
              onChange={(e) => setDateOfBirth(e.target.value)}
              className="form-input"
              required
            />
          </div>

          {error && <div className="error-message">{error}</div>}

          <div className="button-group">
            <button type="submit" className="verify-btn">
              Verify Age
            </button>
            <button type="button" onClick={handleSkip} className="skip-btn">
              Skip (Safe Content Only)
            </button>
          </div>
        </form>

        <div className="age-gate-footer">
          <p className="disclaimer">
            <strong>18+ Only:</strong> Gambling content is restricted to users 18 years and older.
            Please play responsibly.
          </p>
        </div>
      </div>
    </div>
  );
}

export default AgeGate;

