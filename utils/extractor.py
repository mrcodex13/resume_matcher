import fitz       # PyMuPDF
import docx
import os


def extract_text_from_pdf(filepath: str) -> str:
    """Extract all text from a PDF using PyMuPDF."""
    text = ""
    try:
        doc = fitz.open(filepath)
        for page in doc:
            text += page.get_text()
        doc.close()
    except Exception as e:
        print(f"[extractor] PDF error — {os.path.basename(filepath)}: {e}")
    return text


def extract_text_from_docx(filepath: str) -> str:
    """Extract all text from a DOCX file."""
    text = ""
    try:
        doc = docx.Document(filepath)
        for para in doc.paragraphs:
            text += para.text + "\n"
    except Exception as e:
        print(f"[extractor] DOCX error — {os.path.basename(filepath)}: {e}")
    return text


def extract_text(filepath: str) -> str:
    """Route to correct extractor based on file extension."""
    ext = filepath.rsplit('.', 1)[-1].lower()
    if ext == 'pdf':
        return extract_text_from_pdf(filepath)
    elif ext == 'docx':
        return extract_text_from_docx(filepath)
    return ""