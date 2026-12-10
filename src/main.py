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
from typing import Optional
from pydantic import BaseModel, ValidationError
logging.basicConfig(level=logging.INFO)

class SalesModel(BaseModel):
    invoice: str
    stock_code: str
    stock_desc : str
    sales_qty: int
    invoice_date : datetime
    unit_price: float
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
            revenue[satis.stock_code] = revenue.get(satis.stock_code, 0) + satis.sales_qty * satis.unit_price
        except ValidationError as e:
            logging.warning(f"Line {data_reader.line_num} passed! . An exception occurred when creating sales model !:  {e}")
            continue 
print(revenue)

