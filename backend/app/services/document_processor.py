import io
from typing import List, Tuple
import PyPDF2
from docx import Document
from fastapi import UploadFile, HTTPException


class DocumentProcessor:
    """
    Verarbeitet PDF und DOCX Dokumente und extrahiert Text absatzweise.
    """

    @staticmethod
    async def extract_text_from_pdf(file: UploadFile) -> List[str]:
        """
        Extrahiert Text aus PDF-Datei absatzweise.

        Args:
            file: UploadFile Objekt

        Returns:
            Liste von Absätzen (Strings)
        """
        try:
            content = await file.read()
            pdf_reader = PyPDF2.PdfReader(io.BytesIO(content))

            paragraphs = []
            for page in pdf_reader.pages:
                text = page.extract_text()
                # Split by double newlines to get paragraphs
                page_paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
                paragraphs.extend(page_paragraphs)

            return paragraphs
        except Exception as e:
            raise HTTPException(
                status_code=400,
                detail=f"Fehler beim Verarbeiten der PDF-Datei: {str(e)}"
            )

    @staticmethod
    async def extract_text_from_docx(file: UploadFile) -> List[str]:
        """
        Extrahiert Text aus DOCX-Datei absatzweise.

        Args:
            file: UploadFile Objekt

        Returns:
            Liste von Absätzen (Strings)
        """
        try:
            content = await file.read()
            doc = Document(io.BytesIO(content))

            paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
            return paragraphs
        except Exception as e:
            raise HTTPException(
                status_code=400,
                detail=f"Fehler beim Verarbeiten der DOCX-Datei: {str(e)}"
            )

    @staticmethod
    async def process_documents(
        original_file: UploadFile,
        translated_file: UploadFile
    ) -> Tuple[str, str]:
        """
        Verarbeitet beide Dokumente und gibt den kompletten Text zurück.

        Args:
            original_file: Original-Dokument
            translated_file: Übersetztes Dokument

        Returns:
            Tuple (original_text, translated_text)
        """
        # Validiere Dateitypen
        allowed_extensions = ['.pdf', '.docx']

        original_ext = original_file.filename.lower().split('.')[-1]
        translated_ext = translated_file.filename.lower().split('.')[-1]

        if f".{original_ext}" not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail=f"Ungültiger Dateityp für Original: {original_ext}"
            )

        if f".{translated_ext}" not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail=f"Ungültiger Dateityp für Übersetzung: {translated_ext}"
            )

        # Extrahiere Text aus Original
        if original_ext == 'pdf':
            original_paragraphs = await DocumentProcessor.extract_text_from_pdf(original_file)
        else:
            original_paragraphs = await DocumentProcessor.extract_text_from_docx(original_file)

        # Extrahiere Text aus Übersetzung
        if translated_ext == 'pdf':
            translated_paragraphs = await DocumentProcessor.extract_text_from_pdf(translated_file)
        else:
            translated_paragraphs = await DocumentProcessor.extract_text_from_docx(translated_file)

        # Kombiniere Absätze zu vollständigem Text
        original_text = "\n\n".join(original_paragraphs)
        translated_text = "\n\n".join(translated_paragraphs)

        return original_text, translated_text

    @staticmethod
    def align_texts(original: str, translated: str) -> List[Tuple[str, str, int]]:
        """
        Aligned Original- und Übersetzungstext absatzweise.

        Args:
            original: Originaltext
            translated: Übersetzter Text

        Returns:
            Liste von (original_absatz, translated_absatz, absatz_nummer)
        """
        original_paragraphs = [p.strip() for p in original.split('\n\n') if p.strip()]
        translated_paragraphs = [p.strip() for p in translated.split('\n\n') if p.strip()]

        # Einfaches Alignment basierend auf Absatznummer
        aligned = []
        max_len = max(len(original_paragraphs), len(translated_paragraphs))

        for i in range(max_len):
            orig = original_paragraphs[i] if i < len(original_paragraphs) else ""
            trans = translated_paragraphs[i] if i < len(translated_paragraphs) else ""
            aligned.append((orig, trans, i + 1))

        return aligned
