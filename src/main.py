# 1. Komut satırından dosya adını al
# 2. Dosyayı aç, satır satır oku
# 3. Her satırı Satis modeline çevirmeyi dene
# 4. Çeviremezsen logla ve atla
# 5. Geçerli satırlarda SKU başına ciroyu topla
# 6. Sonucu ekrana yazdır


import sys
import csv 
import logging
from datetime import datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ValidationError

logging.basicConfig(level=logging.INFO)

NON_PRODUCT_CODES = {"M", "S", "D", "POST", "DOT", "BANK CHARGES", "AMAZONFEE"}
class SalesModel(BaseModel):
    invoice: str
    stock_code: str
    stock_desc : str
    sales_qty: int
    invoice_date : datetime
    unit_price: Decimal
    customer_id : Optional[str] = None
    customer_country: str


if len(sys.argv) < 2:
    print("Usage: python -m src.main <file_path>")
    sys.exit(1)

data_path = sys.argv[1]

with open(data_path, newline='', mode = 'r') as file:
    data_reader = csv.DictReader(file, delimiter=',', quotechar='"')
    revenue = {}
    for row in data_reader:
        try:
            satis = SalesModel(invoice=row['Invoice'],
                           stock_code=row['StockCode'],
                           stock_desc=row['Description'],
                           sales_qty=row['Quantity'],
                           invoice_date=row['InvoiceDate'],
                           unit_price=row['Price'],
                           customer_id=row['Customer ID'] or None,
                           customer_country=row['Country']
                          )
        except ValidationError as e:
            logging.warning(f"Line {data_reader.line_num} skipped! : invalid record. {e}")
            continue 

        if satis.stock_code in NON_PRODUCT_CODES:
            continue
        if satis.invoice.startswith('C'):
            continue
        revenue[satis.stock_code] = revenue.get(satis.stock_code, 0) + satis.sales_qty * satis.unit_price


top10 =  sorted(revenue.items(), key= lambda item: item[1], reverse=True)[:10] 
for sku, total in top10:
    print(f"{sku:<10} {total:>10.2f}")