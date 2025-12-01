import React, { useState, useEffect } from 'react';
import './AdSlot.css';
import { API_BASE_URL } from '../config';

function AdSlot({ ads, user, position = 'main' }) {
  const [currentAd, setCurrentAd] = useState(null);
  const [adIndex, setAdIndex] = useState(0);

  useEffect(() => {
    if (ads && ads.length > 0) {
      setCurrentAd(ads[adIndex % ads.length]);
    }
  }, [ads, adIndex]);

  const handleAdClick = async () => {
    if (!currentAd || !user) return;

    try {
      await fetch(`${API_BASE_URL}/api/ads/${currentAd.id}/click`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ user_id: user.id })
      });

      // Open ad URL
      window.open(currentAd.click_url, '_blank', 'noopener,noreferrer');
    } catch (err) {
      console.error('Error logging ad click:', err);
      // Still open the URL even if logging fails
      window.open(currentAd.click_url, '_blank', 'noopener,noreferrer');
    }
  };

  const handleAdImpression = async () => {
    if (!currentAd || !user) return;

    try {
      await fetch(`${API_BASE_URL}/api/ads/${currentAd.id}/impression`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ user_id: user.id })
      });
    } catch (err) {
      console.error('Error logging ad impression:', err);
    }
  };

  useEffect(() => {
    if (currentAd) {
      handleAdImpression();
    }
  }, [currentAd]);

  const handleNextAd = () => {
    if (ads && ads.length > 1) {
      setAdIndex((prev) => prev + 1);
    }
  };

  if (!currentAd) {
    return null;
  }

  const isGamblingAd = currentAd.ad_type === 'gambling';

  return (
    <div className={`ad-slot ad-slot-${position}`}>
      <div className={`ad-container ${isGamblingAd ? 'gambling-ad' : ''}`}>
        {isGamblingAd && (
          <div className="gambling-overlay">
            <div className="overlay-badge">18+ Only</div>
            <div className="overlay-text">Play Responsibly</div>
          </div>
        )}
        
        <div className="ad-content" onClick={handleAdClick}>
          {currentAd.image_url ? (
            <img
              src={currentAd.image_url}
              alt={currentAd.title}
              className="ad-image"
              onError={(e) => {
                e.target.style.display = 'none';
                e.target.nextSibling.style.display = 'block';
              }}
            />
          ) : null}
          <div className="ad-text" style={{ display: currentAd.image_url ? 'none' : 'block' }}>
            <h3 className="ad-title">{currentAd.title}</h3>
            {currentAd.advertiser && (
              <p className="ad-advertiser">Sponsored by {currentAd.advertiser}</p>
            )}
            <button className="ad-cta">Learn More</button>
          </div>
        </div>

        {ads.length > 1 && (
          <button className="ad-next" onClick={handleNextAd} aria-label="Next ad">
            →
          </button>
        )}
      </div>

      {isGamblingAd && (
        <div className="gambling-disclaimer">
          <small>
            <strong>18+ Only.</strong> Gambling can be addictive. Please play responsibly.
            BeGambleAware.org
          </small>
        </div>
      )}
    </div>
  );
}

export default AdSlot;

