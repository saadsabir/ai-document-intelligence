
import json
from pathlib import Path

from app.pdf_reader import extract_pdf_text
from app.invoice_parser import parse_invoice


def main():
    pdf_path = "samples/invoice.pdf"

    text = extract_pdf_text(pdf_path)

    invoice = parse_invoice(text)

    output_path = Path("output/invoice.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    output_path.write_text(
        json.dumps(invoice, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print("Invoice successfully processed!")
    print(json.dumps(invoice, indent=4))


if __name__ == "__main__":
    main()
