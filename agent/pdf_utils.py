import pypdf
import io
import re

def extract_text_from_pdf(file):
    """
    Extracts text from a PDF file.

    Args:
        file: A file-like object representing the PDF.

    Returns:
        A string containing the extracted text.
    """
    try:
        pdf_reader = pypdf.PdfReader(file)
        text = ""
        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
        
        # Normalize whitespace
        text = re.sub(r'\s+', ' ', text).strip()

        if not text:
            return "Error: PDF is empty or contains no extractable text."

        return text
    except pypdf.errors.PdfReadError:
        return "Error: Corrupted or invalid PDF file."
    except Exception as e:
        return f"An unexpected error occurred: {e}"
