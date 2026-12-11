from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

file_path = "samples/invoice.pdf"

pdf = canvas.Canvas(file_path, pagesize=A4)

pdf.setFont("Helvetica-Bold", 20)
pdf.drawString(60, 780, "INVOICE")

pdf.setFont("Helvetica", 12)
pdf.drawString(60, 730, "Invoice number: INV-2026-001")
pdf.drawString(60, 700, "Supplier: Swiss Technology SA")
pdf.drawString(60, 670, "Date: 2026-12-10")
pdf.drawString(60, 620, "Description: Software consulting")
pdf.drawString(60, 580, "Subtotal: 1160.00 CHF")
pdf.drawString(60, 550, "VAT: 90.50 CHF")
pdf.drawString(60, 510, "Total: 1250.50 CHF")

pdf.save()

print(f"PDF created: {file_path}")