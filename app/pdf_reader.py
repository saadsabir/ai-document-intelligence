from pathlib import Path
from pypdf import PdfReader

def extract_pdf_text(file_path: str) -> str:
    path = Path(file_path)

    if path.suffix.lower() != ".pdf":
        raise ValueError("The file must be a PDF")
    
    if not path.exists():
        raise FileNotFoundError(f"PDF not found:{path}")
    
    reader = PdfReader(str(path))

    if reader.is_encrypted:
        raise ValueError("The PDF is encrypted")
    
    pages_text = []

    for page in reader.pages:
        text = page.extract_text() or ""
        pages_text.append(text)

    extracted_text = "\n".join(pages_text).strip()

    if not extracted_text:
        raise ValueError("No extractable text found in PDF")

    return extracted_text