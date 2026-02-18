import type { AnalysisResponse, ModelResult, Issue } from '../types';

interface ResultsDashboardProps {
  data: AnalysisResponse;
}

export const ResultsDashboard = ({ data }: ResultsDashboardProps) => {
  const { results, summary } = data;

  return (
    <div className="results-section">
      <div className="summary">
        <h2>Zusammenfassung</h2>
        <div className="summary-grid">
          <div className="summary-item">
            <div className="label">Getestete Modelle</div>
            <div className="value">{summary.total_models}</div>
          </div>
          <div className="summary-item">
            <div className="label">Keine Fehler</div>
            <div className="value" style={{ color: 'var(--success-color)' }}>
              {summary.models_ok}
            </div>
          </div>
          <div className="summary-item">
            <div className="label">Fehler gefunden</div>
            <div className="value" style={{ color: 'var(--error-color)' }}>
              {summary.models_with_issues}
            </div>
          </div>
          <div className="summary-item">
            <div className="label">Gesamt Fehler</div>
            <div className="value">{summary.total_issues}</div>
          </div>
          <div className="summary-item">
            <div className="label">Hoch (Schweregrad)</div>
            <div className="value" style={{ color: 'var(--error-color)' }}>
              {summary.high_severity_issues}
            </div>
          </div>
          <div className="summary-item">
            <div className="label">Mittel (Schweregrad)</div>
            <div className="value" style={{ color: 'var(--warning-color)' }}>
              {summary.medium_severity_issues}
            </div>
          </div>
        </div>
        <div className="consensus">{summary.consensus}</div>
      </div>

      <div className="model-results">
        <h2 style={{ marginBottom: '1.5rem' }}>Ergebnisse pro Modell</h2>
        {results.map((result) => (
          <ModelResultCard key={result.model} result={result} />
        ))}
      </div>
    </div>
  );
};

interface ModelResultCardProps {
  result: ModelResult;
}

const ModelResultCard = ({ result }: ModelResultCardProps) => {
  const statusClass = result.status === 'ok' ? 'status-ok' : 'status-issue';

  return (
    <div className={`model-result ${statusClass}`}>
      <div className="model-result-header">
        <div className="model-name">{result.model}</div>
        <div className={`status-badge ${result.status}`}>
          {result.status === 'ok' ? 'OK' : 'Fehler'}
        </div>
      </div>

      <div className="model-message">{result.message}</div>

      {result.issues && result.issues.length > 0 && (
        <div className="issues-container">
          <h4 style={{ marginBottom: '1rem', fontSize: '1rem' }}>
            Gefundene Probleme ({result.issues.length})
          </h4>
          <ul className="issues-list">
            {result.issues.map((issue, index) => (
              <IssueItem key={index} issue={issue} />
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

interface IssueItemProps {
  issue: Issue;
}

const IssueItem = ({ issue }: IssueItemProps) => {
  return (
    <li className={`issue-item severity-${issue.severity}`}>
      <div className="issue-location">
        <span>{issue.location}</span>
        <span className={`severity-badge ${issue.severity}`}>
          {issue.severity}
        </span>
      </div>
      <div className="issue-description">{issue.description}</div>
    </li>
  );
};
