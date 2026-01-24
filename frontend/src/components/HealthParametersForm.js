import React, { useState } from 'react';
import axios from 'axios';
import './Form.css';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const HealthParametersForm = ({ onSuccess }) => {
  const [formData, setFormData] = useState({
    date: new Date().toISOString().split('T')[0],
    blood_pressure_systolic: '',
    blood_pressure_diastolic: '',
    heart_rate: '',
    weight: '',
    temperature: '',
    blood_sugar: '',
    notes: ''
  });

  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState({ type: '', text: '' });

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
      // Convert empty strings to null for optional fields
      const payload = {
        ...formData,
        blood_pressure_systolic: formData.blood_pressure_systolic ? parseInt(formData.blood_pressure_systolic) : null,
        blood_pressure_diastolic: formData.blood_pressure_diastolic ? parseInt(formData.blood_pressure_diastolic) : null,
        heart_rate: formData.heart_rate ? parseInt(formData.heart_rate) : null,
        weight: formData.weight ? parseFloat(formData.weight) : null,
        temperature: formData.temperature ? parseFloat(formData.temperature) : null,
        blood_sugar: formData.blood_sugar ? parseFloat(formData.blood_sugar) : null,
        notes: formData.notes || null
      };

      const response = await axios.post(`${API_URL}/api/health-parameters`, payload);
      
      if (response.data.success) {
        setMessage({ type: 'success', text: 'Health parameters saved successfully!' });
        // Reset form
        setFormData({
          date: new Date().toISOString().split('T')[0],
          blood_pressure_systolic: '',
          blood_pressure_diastolic: '',
          heart_rate: '',
          weight: '',
          temperature: '',
          blood_sugar: '',
          notes: ''
        });
        if (onSuccess) onSuccess();
      }
    } catch (error) {
      setMessage({
        type: 'error',
        text: error.response?.data?.detail || 'Failed to save health parameters. Please try again.'
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="form-container">
      <h2>Health Parameters</h2>
      <form onSubmit={handleSubmit} className="health-form">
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
            <label htmlFor="blood_pressure_systolic">Blood Pressure - Systolic (mmHg)</label>
            <input
              type="number"
              id="blood_pressure_systolic"
              name="blood_pressure_systolic"
              value={formData.blood_pressure_systolic}
              onChange={handleChange}
              min="0"
              max="300"
            />
          </div>

          <div className="form-group">
            <label htmlFor="blood_pressure_diastolic">Blood Pressure - Diastolic (mmHg)</label>
            <input
              type="number"
              id="blood_pressure_diastolic"
              name="blood_pressure_diastolic"
              value={formData.blood_pressure_diastolic}
              onChange={handleChange}
              min="0"
              max="200"
            />
          </div>
        </div>

        <div className="form-row">
          <div className="form-group">
            <label htmlFor="heart_rate">Heart Rate (bpm)</label>
            <input
              type="number"
              id="heart_rate"
              name="heart_rate"
              value={formData.heart_rate}
              onChange={handleChange}
              min="0"
              max="300"
            />
          </div>

          <div className="form-group">
            <label htmlFor="weight">Weight (kg)</label>
            <input
              type="number"
              id="weight"
              name="weight"
              value={formData.weight}
              onChange={handleChange}
              min="0"
              step="0.1"
            />
          </div>
        </div>

        <div className="form-row">
          <div className="form-group">
            <label htmlFor="temperature">Temperature (°C)</label>
            <input
              type="number"
              id="temperature"
              name="temperature"
              value={formData.temperature}
              onChange={handleChange}
              min="30"
              max="45"
              step="0.1"
            />
          </div>

          <div className="form-group">
            <label htmlFor="blood_sugar">Blood Sugar (mg/dL)</label>
            <input
              type="number"
              id="blood_sugar"
              name="blood_sugar"
              value={formData.blood_sugar}
              onChange={handleChange}
              min="0"
              step="0.1"
            />
          </div>
        </div>

        <div className="form-group">
          <label htmlFor="notes">Notes</label>
          <textarea
            id="notes"
            name="notes"
            value={formData.notes}
            onChange={handleChange}
            rows="4"
            placeholder="Any additional notes about your health..."
          />
        </div>

        {message.text && (
          <div className={`message ${message.type}`}>
            {message.text}
          </div>
        )}

        <button type="submit" className="submit-button" disabled={loading}>
          {loading ? 'Saving...' : 'Save Health Parameters'}
        </button>
      </form>
    </div>
  );
};

export default HealthParametersForm;
