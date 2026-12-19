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
from pydantic import BaseModel, ConfigDict, ValidationError

logging.basicConfig(level=logging.INFO)

NON_PRODUCT_CODES = {"M", "S", "D", "POST", "DOT", "BANK CHARGES", "AMAZONFEE"}

class SalesModel(BaseModel):
    model_config = ConfigDict(extra="forbid")
    invoice: str
    stock_code: str
    stock_desc : str
    sales_qty: int
    invoice_date : datetime
    unit_price: Decimal
    customer_id : Optional[str] = None
    customer_country: str

def parse_row(row): 
    return SalesModel(invoice = row["Invoice"],
                                stock_code = row['StockCode'],
                                stock_desc = row['Description'],
                                sales_qty = row["Quantity"],
                                invoice_date = row["InvoiceDate"],
                                unit_price = row["Price"],
                                customer_id = row["Customer ID"] or None,
                                customer_country = row["Country"]
                                )

def load_sales(path):
    sales = []
    with open(path, "r", newline= '' ) as file :
        datareader = csv.DictReader(file, delimiter=',', quotechar='"')
        for row in datareader:
            try:
                sales.append(parse_row(row))
            except ValidationError as e:
                logging.warning(f"Line {datareader.line_num} skipped . An Error occured : {e}")
        return sales

def compute_revenue(sales) : 
    revenue = dict()
    for sale in sales:
        if sale.invoice.startswith('C'):
            continue
        if sale.stock_code in NON_PRODUCT_CODES:
            continue
        revenue[sale.stock_code] = revenue.get(sale.stock_code,0) + sale.sales_qty * sale.unit_price
    return revenue

def top_n(revenue, n = 10):
    result = sorted(revenue.items(), key= lambda item: item[1], reverse=True)[:n] 
    return result


def main():
    if len(sys.argv) < 2:
        print("Usage: python -m src.main <file_path>")
        sys.exit(1)

    sales = load_sales(sys.argv[1])
    revenue = compute_revenue(sales)
    for sku, total in top_n(revenue):
        print(f"{sku:<10} {total:>10.2f}")


if __name__ == "__main__":
    main()


