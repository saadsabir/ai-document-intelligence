
import json
from pathlib import Path

from app.invoice_service import process_invoice


def main():
    pdf_path = Path("samples/invoice.pdf")

    result = process_invoice(pdf_path)

    if not result["success"]:
        print(f"Error processing invoice: {result['error']}")
        return

    invoice = result["data"]

    output_path = Path("output/invoice.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    json_content = json.dumps(invoice, indent=4, ensure_ascii=False, default=str)

    output_path.write_text(
        json_content,
        encoding="utf-8"
    )

    print("Invoice successfully processed!")
    print(json_content)


if __name__ == "__main__":
    main()
