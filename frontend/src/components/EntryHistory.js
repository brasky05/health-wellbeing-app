import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './Form.css';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const EntryHistory = () => {
  const [healthParams, setHealthParams] = useState([]);
  const [journalEntries, setJournalEntries] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchEntries();
  }, []);

  const fetchEntries = async () => {
    setLoading(true);
    setError(null);
    try {
      const [healthResponse, journalResponse] = await Promise.all([
        axios.get(`${API_URL}/api/health-parameters?limit=20`),
        axios.get(`${API_URL}/api/journal-entries?limit=20`)
      ]);

      // Handle health parameters - support both old and new API formats
      if (healthResponse.data.success) {
        let healthData = healthResponse.data.data;
        // New v1 API format: data.items is the array
        if (healthData && healthData.items && Array.isArray(healthData.items)) {
          setHealthParams(healthData.items);
        }
        // Old API format: data is the array directly
        else if (Array.isArray(healthData)) {
          setHealthParams(healthData);
        }
        // Fallback: ensure it's always an array
        else {
          setHealthParams([]);
        }
      } else {
        setHealthParams([]);
      }

      // Handle journal entries - support both old and new API formats
      if (journalResponse.data.success) {
        let journalData = journalResponse.data.data;
        // New v1 API format: data.items is the array
        if (journalData && journalData.items && Array.isArray(journalData.items)) {
          setJournalEntries(journalData.items);
        }
        // Old API format: data is the array directly
        else if (Array.isArray(journalData)) {
          setJournalEntries(journalData);
        }
        // Fallback: ensure it's always an array
        else {
          setJournalEntries([]);
        }
      } else {
        setJournalEntries([]);
      }
    } catch (err) {
      setError('Failed to load entries. Please try again.');
      console.error('Error fetching entries:', err);
      // Set empty arrays on error to prevent map errors
      setHealthParams([]);
      setJournalEntries([]);
    } finally {
      setLoading(false);
    }
  };

  const formatDate = (dateString) => {
    if (!dateString) return 'N/A';
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', { 
      year: 'numeric', 
      month: 'short', 
      day: 'numeric' 
    });
  };

  if (loading) {
    return (
      <div className="history-container">
        <h2>Entry History</h2>
        <div className="loading">Loading entries...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="history-container">
        <h2>Entry History</h2>
        <div className="error-message">{error}</div>
        <button onClick={fetchEntries} className="retry-button">Retry</button>
      </div>
    );
  }

  return (
    <div className="history-container">
      <div className="history-header">
        <h2>Entry History</h2>
        <button onClick={fetchEntries} className="refresh-button">Refresh</button>
      </div>

      <div className="history-sections">
        <div className="history-section">
          <h3>Health Parameters</h3>
          {!Array.isArray(healthParams) || healthParams.length === 0 ? (
            <p className="no-entries">No health parameters recorded yet.</p>
          ) : (
            <div className="entries-list">
              {healthParams.map((entry) => (
                <div key={entry.id} className="entry-card">
                  <div className="entry-date">{formatDate(entry.date)}</div>
                  <div className="entry-details">
                    {entry.blood_pressure_systolic && entry.blood_pressure_diastolic && (
                      <div className="detail-item">
                        <span className="label">Blood Pressure:</span>
                        <span className="value">{entry.blood_pressure_systolic}/{entry.blood_pressure_diastolic} mmHg</span>
                      </div>
                    )}
                    {entry.heart_rate && (
                      <div className="detail-item">
                        <span className="label">Heart Rate:</span>
                        <span className="value">{entry.heart_rate} bpm</span>
                      </div>
                    )}
                    {entry.weight && (
                      <div className="detail-item">
                        <span className="label">Weight:</span>
                        <span className="value">{entry.weight} kg</span>
                      </div>
                    )}
                    {entry.temperature && (
                      <div className="detail-item">
                        <span className="label">Temperature:</span>
                        <span className="value">{entry.temperature} °C</span>
                      </div>
                    )}
                    {entry.blood_sugar && (
                      <div className="detail-item">
                        <span className="label">Blood Sugar:</span>
                        <span className="value">{entry.blood_sugar} mg/dL</span>
                      </div>
                    )}
                    {entry.notes && (
                      <div className="detail-item notes">
                        <span className="label">Notes:</span>
                        <span className="value">{entry.notes}</span>
                      </div>
                    )}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        <div className="history-section">
          <h3>Journal Entries</h3>
          {!Array.isArray(journalEntries) || journalEntries.length === 0 ? (
            <p className="no-entries">No journal entries recorded yet.</p>
          ) : (
            <div className="entries-list">
              {journalEntries.map((entry) => (
                <div key={entry.id} className="entry-card">
                  <div className="entry-date">{formatDate(entry.date)}</div>
                  <div className="entry-details">
                    {entry.mood && (
                      <div className="detail-item">
                        <span className="label">Mood:</span>
                        <span className="value">{entry.mood}</span>
                      </div>
                    )}
                    {entry.energy_level && (
                      <div className="detail-item">
                        <span className="label">Energy Level:</span>
                        <span className="value">{entry.energy_level}/10</span>
                      </div>
                    )}
                    {entry.sleep_hours && (
                      <div className="detail-item">
                        <span className="label">Sleep:</span>
                        <span className="value">{entry.sleep_hours} hours</span>
                      </div>
                    )}
                    {entry.exercise_minutes && (
                      <div className="detail-item">
                        <span className="label">Exercise:</span>
                        <span className="value">{entry.exercise_minutes} minutes</span>
                      </div>
                    )}
                    {entry.stress_level && (
                      <div className="detail-item">
                        <span className="label">Stress Level:</span>
                        <span className="value">{entry.stress_level}/10</span>
                      </div>
                    )}
                    {entry.journal_text && (
                      <div className="detail-item notes">
                        <span className="label">Journal:</span>
                        <span className="value">{entry.journal_text}</span>
                      </div>
                    )}
                    {entry.gratitude && (
                      <div className="detail-item notes">
                        <span className="label">Gratitude:</span>
                        <span className="value">{entry.gratitude}</span>
                      </div>
                    )}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default EntryHistory;
