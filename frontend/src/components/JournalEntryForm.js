import React, { useState } from 'react';
import axios from 'axios';
import './Form.css';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const JournalEntryForm = ({ onSuccess }) => {
  const [formData, setFormData] = useState({
    date: new Date().toISOString().split('T')[0],
    mood: '',
    energy_level: '',
    sleep_hours: '',
    exercise_minutes: '',
    stress_level: '',
    journal_text: '',
    gratitude: ''
  });

  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState({ type: '', text: '' });

  const moodOptions = [
    'Excellent', 'Very Good', 'Good', 'Okay', 'Not Great', 'Poor'
  ];

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value === '' ? '' : value
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setMessage({ type: '', text: '' });

    try {
      const payload = {
        ...formData,
        mood: formData.mood || null,
        energy_level: formData.energy_level ? parseInt(formData.energy_level) : null,
        sleep_hours: formData.sleep_hours ? parseFloat(formData.sleep_hours) : null,
        exercise_minutes: formData.exercise_minutes ? parseInt(formData.exercise_minutes) : null,
        stress_level: formData.stress_level ? parseInt(formData.stress_level) : null,
        journal_text: formData.journal_text || null,
        gratitude: formData.gratitude || null
      };

      const response = await axios.post(`${API_URL}/api/journal-entries`, payload);
      
      if (response.data.success) {
        setMessage({ type: 'success', text: 'Journal entry saved successfully!' });
        // Reset form
        setFormData({
          date: new Date().toISOString().split('T')[0],
          mood: '',
          energy_level: '',
          sleep_hours: '',
          exercise_minutes: '',
          stress_level: '',
          journal_text: '',
          gratitude: ''
        });
        if (onSuccess) onSuccess();
      }
    } catch (error) {
      setMessage({
        type: 'error',
        text: error.response?.data?.detail || 'Failed to save journal entry. Please try again.'
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="form-container">
      <h2>Well-being Journal Entry</h2>
      <form onSubmit={handleSubmit} className="journal-form">
        <div className="form-group">
          <label htmlFor="date">Date *</label>
          <input
            type="date"
            id="date"
            name="date"
            value={formData.date}
            onChange={handleChange}
            required
          />
        </div>

        <div className="form-row">
          <div className="form-group">
            <label htmlFor="mood">Mood</label>
            <select
              id="mood"
              name="mood"
              value={formData.mood}
              onChange={handleChange}
            >
              <option value="">Select mood...</option>
              {moodOptions.map(mood => (
                <option key={mood} value={mood}>{mood}</option>
              ))}
            </select>
          </div>

          <div className="form-group">
            <label htmlFor="energy_level">Energy Level (1-10)</label>
            <input
              type="number"
              id="energy_level"
              name="energy_level"
              value={formData.energy_level}
              onChange={handleChange}
              min="1"
              max="10"
              placeholder="1-10"
            />
          </div>
        </div>

        <div className="form-row">
          <div className="form-group">
            <label htmlFor="sleep_hours">Sleep Hours</label>
            <input
              type="number"
              id="sleep_hours"
              name="sleep_hours"
              value={formData.sleep_hours}
              onChange={handleChange}
              min="0"
              max="24"
              step="0.5"
              placeholder="Hours"
            />
          </div>

          <div className="form-group">
            <label htmlFor="exercise_minutes">Exercise (minutes)</label>
            <input
              type="number"
              id="exercise_minutes"
              name="exercise_minutes"
              value={formData.exercise_minutes}
              onChange={handleChange}
              min="0"
              placeholder="Minutes"
            />
          </div>
        </div>

        <div className="form-group">
          <label htmlFor="stress_level">Stress Level (1-10)</label>
          <input
            type="range"
            id="stress_level"
            name="stress_level"
            value={formData.stress_level || 5}
            onChange={handleChange}
            min="1"
            max="10"
            className="slider"
          />
          <div className="slider-value">{formData.stress_level || 5}</div>
        </div>

        <div className="form-group">
          <label htmlFor="journal_text">Journal Entry</label>
          <textarea
            id="journal_text"
            name="journal_text"
            value={formData.journal_text}
            onChange={handleChange}
            rows="6"
            placeholder="How are you feeling today? What happened? What are you thinking about?"
          />
        </div>

        <div className="form-group">
          <label htmlFor="gratitude">Gratitude</label>
          <textarea
            id="gratitude"
            name="gratitude"
            value={formData.gratitude}
            onChange={handleChange}
            rows="3"
            placeholder="What are you grateful for today?"
          />
        </div>

        {message.text && (
          <div className={`message ${message.type}`}>
            {message.text}
          </div>
        )}

        <button type="submit" className="submit-button" disabled={loading}>
          {loading ? 'Saving...' : 'Save Journal Entry'}
        </button>
      </form>
    </div>
  );
};

export default JournalEntryForm;
