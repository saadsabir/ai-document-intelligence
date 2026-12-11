
from app.invoice_parser import parse_invoice


def test_parse_invoice():
    text = """
    Invoice number: INV-2026-001
    Supplier: Swiss Technology SA
    Date: 2026-12-10
    Total: 1250.50 CHF
    """

    result = parse_invoice(text)

    assert result["invoice_number"] == "INV-2026-001"
    assert result["supplier"] == "Swiss Technology SA"
    assert result["total"] == "1250.50"
    assert result["currency"] == "CHF"


def test_missing_invoice_number():
    result = parse_invoice("Supplier: Example SA")

    assert result["invoice_number"] is None
