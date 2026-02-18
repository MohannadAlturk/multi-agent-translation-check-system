import { useState } from 'react';
import { UploadForm } from './components/UploadForm';
import { ResultsDashboard } from './components/ResultsDashboard';
import type { AnalysisResponse } from './types';
import './styles/App.css';

function App() {
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [analysisData, setAnalysisData] = useState<AnalysisResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleAnalysisStart = () => {
    setIsAnalyzing(true);
    setError(null);
    setAnalysisData(null);
  };

  const handleAnalysisComplete = (data: AnalysisResponse) => {
    setAnalysisData(data);
    setIsAnalyzing(false);
  };

  const handleError = (errorMessage: string) => {
    setError(errorMessage);
    setIsAnalyzing(false);
  };

  const handleReset = () => {
    setAnalysisData(null);
    setError(null);
    setIsAnalyzing(false);
  };

  return (
    <div className="app">
      <div className="container">
        <header className="header">
          <h1>Multi-LLM Translation QA System</h1>
          <p>Qualitätssicherung für Übersetzungen mit mehreren KI-Modellen</p>
        </header>

        {error && (
          <div className="error">
            <strong>Fehler:</strong> {error}
          </div>
        )}

        {!analysisData && !isAnalyzing && (
          <UploadForm
            onAnalysisStart={handleAnalysisStart}
            onAnalysisComplete={handleAnalysisComplete}
            onError={handleError}
          />
        )}

        {isAnalyzing && (
          <div className="loading">
            <div className="loading-spinner"></div>
            <h3>Analyse läuft...</h3>
            <p>Die ausgewählten LLM-Modelle prüfen die Übersetzung. Dies kann einige Minuten dauern.</p>
          </div>
        )}

        {analysisData && !isAnalyzing && (
          <>
            <ResultsDashboard data={analysisData} />
            <div style={{ marginTop: '2rem', textAlign: 'center' }}>
              <button
                onClick={handleReset}
                className="analyze-button"
                style={{ maxWidth: '300px' }}
              >
                Neue Analyse starten
              </button>
            </div>
          </>
        )}
      </div>
    </div>
  );
}

export default App;
