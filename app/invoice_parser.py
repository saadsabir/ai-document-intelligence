
import re


def extract_field(pattern: str, text: str) -> str | None:
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(1).strip() if match else None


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
        "total": extract_field(
            r"(?m)^\s*Total:\s*([\d.]+)", text
        ),
        "currency": "CHF"
    }

    return invoice
