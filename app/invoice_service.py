from app.pdf_reader import extract_pdf_text
from app.invoice_parser import parse_invoice
from app.invoice_validator import validate_invoice
from pathlib import Path

def process_invoice(pdf_path: Path) -> dict:
    pdf_text = extract_pdf_text(pdf_path)
    invoice_data = parse_invoice(pdf_text)
    is_valid = validate_invoice(invoice_data)
    
    if not is_valid:
        return {
            "success": False,
            "data": None,
            "error": "Invalid invoice data"
        }
    
    return {
        "success": True,
        "data": invoice_data,
        "error": None
    }
