import pytest

from app.pdf_reader import extract_pdf_text

def test_extract_pdf_text_success():
    pdf_path = "samples/invoice.pdf"

    text = extract_pdf_text(pdf_path)

    assert isinstance(text, str)
    assert len(text) > 0

def test_pdf_not_found():
    pdf_path = "samples/invoice_not_found.pdf"

    with pytest.raises(FileNotFoundError):
        extract_pdf_text(pdf_path)

def test_invalid_file_extension():
    pdf_path = "samples/invoice.txt"

    with pytest.raises(ValueError, match="The file must be a PDF"):
        extract_pdf_text(pdf_path)