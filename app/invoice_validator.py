from decimal import Decimal

invoice = {
    "invoice_number": "INV-2026-001",
    "supplier": "Swiss Technology SA",
    "subtotal": 1160.00,
    "vat": 90.50,
    "currency": "CHF"
}

#TODO 0 : ajouter une fonction calculate_total(invoice)
def calculate_total(invoice):
    return Decimal(str(invoice["subtotal"])) + Decimal(str(invoice["vat"]))

# TODO 1 : calculer le montant total
total = calculate_total(invoice)

# TODO 2 : afficher le résultat sous cette forme :
# Invoice INV-2026-001
# Supplier: Swiss Technology SA
# Total: 1250.50 CHF
print(f"Invoice {invoice['invoice_number']}")
print(f"Supplier: {invoice['supplier']}")

threshold = 1000

# TODO 3 : vérifier si le total dépasse 1000 CHF, verifier que la devise est bien "CHF" avant d'afficher le total
if total > threshold and invoice["currency"] == "CHF":
    print(f"Total in CHF: {total:.2f} {invoice['currency']}")
    print(f"The total amount exceeds {threshold} CHF")

# TODO 4 : ajouter une nouvelle clé "status" à l'objet invoice
invoice["status"] = "Pending"
print(f"Invoice status: {invoice['status']}")

#TODO 5 : ajouter validate_invoice(invoice)
def validate_invoice(invoice):
    if  not invoice.get("invoice_number"):
        return False
    
    if not invoice.get("supplier"):
        return False
    subtotal = invoice.get("subtotal")
    vat = invoice.get("vat")
    
    # Vérifier les types
    if (
        not isinstance(subtotal, (int, Decimal))
        or isinstance(subtotal, bool)
        or not isinstance(vat, (int, Decimal))
        or isinstance(vat, bool)
    ):
        return False

    # Vérifier le montant total
    total = Decimal(str(subtotal)) + Decimal(str(vat))

    if total <= 0:
        return False
    
    if invoice.get("currency") != "CHF":
        return False
    
    return True


# Cas 1 : facture valide
invoice_1 = {
    "invoice_number": "INV-001",
    "supplier": "Example SA",
    "subtotal": 1000.00,
    "vat": 81.00,
    "currency": "CHF"
}

# Cas 2 : montant négatif
invoice_2 = {
    "invoice_number": "INV-002",
    "supplier": "Example SA",
    "subtotal": -100.00,
    "vat": 8.10,
    "currency": "CHF"
}

# Cas 3 : montant sous forme de texte
invoice_3 = {
    "invoice_number": "INV-003",
    "supplier": "Example SA",
    "subtotal": "1000.00",
    "vat": 81.00,
    "currency": "CHF"
}

print(f"Invoice 1 is valid: {validate_invoice(invoice)}")  # True
print(f"Invoice 1 is valid: {validate_invoice(invoice_1)}")  # True
print(f"Invoice 2 is valid: {validate_invoice(invoice_2)}")  # False
print(f"Invoice 3 is valid: {validate_invoice(invoice_3)}")  # False