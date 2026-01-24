import React, { useState } from 'react';
import './App.css';
import HealthParametersForm from './components/HealthParametersForm';
import JournalEntryForm from './components/JournalEntryForm';
import EntryHistory from './components/EntryHistory';

function App() {
  const [activeTab, setActiveTab] = useState('health');
  const [refreshTrigger, setRefreshTrigger] = useState(0);

  const handleSubmitSuccess = () => {
    setRefreshTrigger(prev => prev + 1);
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>Health & Well-being Journal</h1>
        <p>Track your health parameters and daily well-being</p>
      </header>

      <div className="App-container">
        <div className="tabs">
          <button
            className={activeTab === 'health' ? 'tab active' : 'tab'}
            onClick={() => setActiveTab('health')}
          >
            Health Parameters
          </button>
          <button
            className={activeTab === 'journal' ? 'tab active' : 'tab'}
            onClick={() => setActiveTab('journal')}
          >
            Journal Entry
          </button>
          <button
            className={activeTab === 'history' ? 'tab active' : 'tab'}
            onClick={() => setActiveTab('history')}
          >
            History
          </button>
        </div>

        <div className="tab-content">
          {activeTab === 'health' && (
            <HealthParametersForm onSuccess={handleSubmitSuccess} />
          )}
          {activeTab === 'journal' && (
            <JournalEntryForm onSuccess={handleSubmitSuccess} />
          )}
          {activeTab === 'history' && (
            <EntryHistory key={refreshTrigger} />
          )}
        </div>
      </div>
    </div>
  );
}

export default App;
