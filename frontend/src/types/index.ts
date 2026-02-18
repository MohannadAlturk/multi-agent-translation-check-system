export type ModelStatus = 'ok' | 'issue';

export interface Issue {
  location: string;
  description: string;
  severity: 'hoch' | 'mittel';
}

export interface ModelResult {
  model: string;
  status: ModelStatus;
  message: string;
  issues: Issue[];
}

export interface AnalysisSummary {
  total_models: number;
  models_ok: number;
  models_with_issues: number;
  ok_models: string[];
  issue_models: string[];
  total_issues: number;
  high_severity_issues: number;
  medium_severity_issues: number;
  overall_status: 'ok' | 'issues_found';
  consensus: string;
}

export interface AnalysisResponse {
  results: ModelResult[];
  summary: AnalysisSummary;
}

export interface AvailableModelsResponse {
  models: string[];
  count: number;
}
