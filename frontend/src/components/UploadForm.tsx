import { useState, useEffect } from 'react';
import { apiService } from '../services/api';

interface UploadFormProps {
  onAnalysisStart: () => void;
  onAnalysisComplete: (data: any) => void;
  onError: (error: string) => void;
}

export const UploadForm = ({
  onAnalysisStart,
  onAnalysisComplete,
  onError,
}: UploadFormProps) => {
  const [originalFile, setOriginalFile] = useState<File | null>(null);
  const [translatedFile, setTranslatedFile] = useState<File | null>(null);
  const [availableModels, setAvailableModels] = useState<string[]>([]);
  const [selectedModels, setSelectedModels] = useState<string[]>([]);
  const [isSubmitting, setIsSubmitting] = useState(false);

  useEffect(() => {
    loadAvailableModels();
  }, []);

  const loadAvailableModels = async () => {
    try {
      const response = await apiService.getAvailableModels();
      setAvailableModels(response.models);
      // Select all models by default
      setSelectedModels(response.models);
    } catch (error) {
      console.error('Failed to load models:', error);
      onError('Fehler beim Laden der verfügbaren Modelle');
    }
  };

  const handleOriginalFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setOriginalFile(e.target.files[0]);
    }
  };

  const handleTranslatedFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setTranslatedFile(e.target.files[0]);
    }
  };

  const handleModelToggle = (model: string) => {
    setSelectedModels((prev) =>
      prev.includes(model)
        ? prev.filter((m) => m !== model)
        : [...prev, model]
    );
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!originalFile || !translatedFile) {
      onError('Bitte wählen Sie beide Dateien aus');
      return;
    }

    if (selectedModels.length === 0) {
      onError('Bitte wählen Sie mindestens ein Modell aus');
      return;
    }

    setIsSubmitting(true);
    onAnalysisStart();

    try {
      const response = await apiService.analyzeTranslation(
        originalFile,
        translatedFile,
        selectedModels
      );
      onAnalysisComplete(response);
    } catch (error: any) {
      console.error('Analysis failed:', error);
      const errorMessage = error.response?.data?.detail || error.message || 'Fehler bei der Analyse';
      onError(errorMessage);
    } finally {
      setIsSubmitting(false);
    }
  };

  const canSubmit = originalFile && translatedFile && selectedModels.length > 0 && !isSubmitting;

  return (
    <div className="upload-section">
      <h2>Dokumente hochladen</h2>
      <form onSubmit={handleSubmit}>
        <div className="file-upload">
          <label htmlFor="original-file">Originaldokument (PDF oder DOCX)</label>
          <input
            id="original-file"
            type="file"
            accept=".pdf,.docx"
            onChange={handleOriginalFileChange}
            disabled={isSubmitting}
          />
          {originalFile && (
            <p style={{ marginTop: '0.5rem', fontSize: '0.875rem', color: 'var(--text-secondary)' }}>
              Ausgewählt: {originalFile.name}
            </p>
          )}
        </div>

        <div className="file-upload">
          <label htmlFor="translated-file">Übersetzung (PDF oder DOCX)</label>
          <input
            id="translated-file"
            type="file"
            accept=".pdf,.docx"
            onChange={handleTranslatedFileChange}
            disabled={isSubmitting}
          />
          {translatedFile && (
            <p style={{ marginTop: '0.5rem', fontSize: '0.875rem', color: 'var(--text-secondary)' }}>
              Ausgewählt: {translatedFile.name}
            </p>
          )}
        </div>

        <div className="model-selection">
          <h3>LLM-Modelle auswählen</h3>
          <div className="model-checkboxes">
            {availableModels.map((model) => (
              <div key={model} className="model-checkbox">
                <input
                  type="checkbox"
                  id={`model-${model}`}
                  checked={selectedModels.includes(model)}
                  onChange={() => handleModelToggle(model)}
                  disabled={isSubmitting}
                />
                <label htmlFor={`model-${model}`}>{model}</label>
              </div>
            ))}
          </div>
          {selectedModels.length > 0 && (
            <p style={{ marginTop: '1rem', fontSize: '0.875rem', color: 'var(--text-secondary)' }}>
              {selectedModels.length} Modell(e) ausgewählt
            </p>
          )}
        </div>

        <button
          type="submit"
          className="analyze-button"
          disabled={!canSubmit}
        >
          {isSubmitting ? 'Analyse läuft...' : 'Analyse starten'}
        </button>
      </form>
    </div>
  );
};
