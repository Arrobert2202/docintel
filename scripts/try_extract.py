from app.extraction import extract_invoice

SAMPLE = """
SC Exemplu SRL
Factura nr. FA-1042 din 12.11.2026
Client: Test Client SRL
1 x Servicii consultanta     1000.00 RON
2 x Licenta software          250.00 RON  =  500.00 RON
Total fara TVA: 1500.00 RON
TVA 21%: 315.00 RON
Total de plata: 1815.00 RON
"""

if __name__ == "__main__":
    print(extract_invoice(SAMPLE).model_dump_json(indent=2))