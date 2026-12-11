
import re
from decimal import Decimal

def extract_field(pattern: str, text: str) -> str | None:
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(1).strip() if match else None


def extract_amount(pattern: str, text: str) -> Decimal | None:
    value = extract_field(pattern, text)
    return Decimal(value) if value is not None else None


def parse_invoice(text: str) -> dict:
    invoice = {
        "invoice_number": extract_field(
            r"Invoice number:\s*(.+)", text
        ),
        "supplier": extract_field(
            r"Supplier:\s*(.+)", text
        ),
        "date": extract_field(
            r"Date:\s*(\d{4}-\d{2}-\d{2})", text
        ),
        "subtotal": extract_amount(
            r"(?m)^\s*Subtotal:\s*([\d.]+)", text
        ),
        "vat": extract_amount(
            r"(?m)^\s*VAT:\s*([\d.]+)", text
        ),
        "total": extract_amount(
            r"(?m)^\s*Total:\s*([\d.]+)", text
        ),
        "currency": extract_field(
            r"(?m)^\s*Total:\s*[\d.]+\s*([A-Z]{3})", text
        ),
    }

    return invoice
