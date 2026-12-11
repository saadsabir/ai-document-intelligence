from decimal import Decimal
from app.invoice_validator import validate_invoice

def test_valid_invoice():
    invoice = {
        "invoice_number": "INV-001",
        "supplier": "Example SA",
        "subtotal": Decimal("1000.00"),
        "vat": Decimal("81.00"),
        "currency": "CHF"
    }

    validation_result = validate_invoice(invoice)

    assert validation_result is True


def test_missing_invoice_number():
    invoice = {
        "supplier": "Example SA",
        "subtotal": Decimal("1000.00"),
        "vat": Decimal("81.00"),
        "currency": "CHF"
    }
    validation_result = validate_invoice(invoice)

    assert validation_result is False   


