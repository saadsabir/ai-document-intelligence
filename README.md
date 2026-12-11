# AI Document Intelligence

Petit projet Python qui extrait des informations d'une facture PDF et les enregistre au format JSON.

## Problème métier

Les factures contiennent des données utiles comme le numéro de facture, le fournisseur, la date et le montant total. Leur saisie manuelle prend du temps et peut entraîner des erreurs. Ce projet illustre l'automatisation de cette extraction pour un format de facture simple et connu.

## Architecture

Le traitement suit ces étapes :

1. `create_sample.py` génère une facture d'exemple dans `samples/invoice.pdf`.
2. `main.py` orchestre le traitement :
   - `app/pdf_reader.py` extrait le texte du PDF avec `pypdf`.
   - `app/invoice_parser.py` repère les champs de la facture à l'aide d'expressions régulières.
   - Le résultat est enregistré dans `output/invoice.json`.

Le parseur attend des champs avec des libellés connus et définit actuellement la devise à `CHF`.

## Technologies

- Python 3.10 ou supérieur
- `pypdf` pour extraire le texte des PDF
- `reportlab` pour générer la facture d'exemple
- `pytest` pour exécuter les tests
- Bibliothèque standard Python (`json`, `pathlib`, `re`)

## Installation et exécution

Exécutez ces commandes depuis la racine du projet :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Générez la facture d'exemple, puis traitez-la :

```bash
python create_sample.py
python main.py
```

Le résultat est enregistré dans `output/invoice.json`. Pour lancer les tests :

```bash
python -m pytest -v
```

## Exemple de sortie JSON

```json
{
    "invoice_number": "INV-2026-001",
    "supplier": "Swiss Technology SA",
    "date": "2026-12-10",
    "total": "1250.50",
    "currency": "CHF"
}
```