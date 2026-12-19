import logging
import csv
from decimal import Decimal
from datetime import datetime
from typing import Optional
from pydantic import ValidationError, BaseModel




NON_PRODUCT_CODES = ['M', 'S', 'D']

class SalesModel(BaseModel):
    invoice : str
    stock_code : str
    stock_description : str
    sales_qty : int
    invoice_date : datetime
    unit_price : Decimal
    customer_id : Optional[str] = None
    country : str
    

with open('dataSource/sample_data.csv', "r", newline= '' ) as file :
    
        datareader = csv.DictReader(file, delimiter=',')
        revenue = dict()
        for line in datareader:
            try:
                sale = SalesModel(invoice = line["Invoice"],
                                stock_code = line['StockCode'],
                                stock_description = line['Description'],
                                sales_qty = line["Quantity"],
                                invoice_date = line["InvoiceDate"],
                                unit_price = line["Price"],
                                customer_id = line["Customer ID"] or None,
                                country = line["Country"]
                                )
            except ValidationError as e:
                logging.warning(f"Line {datareader.line_num} skipped . An Error occured : {e}")
                continue

            if sale.invoice.startswith('C'):
                continue
            if sale.stock_code in NON_PRODUCT_CODES:
                continue
            revenue[sale.stock_code] = revenue.get(sale.stock_code,0) + sale.sales_qty * sale.unit_price
print(len(revenue))



            
