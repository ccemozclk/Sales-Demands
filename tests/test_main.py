import pytest
from decimal import Decimal
from pydantic import ValidationError
from src.main import parse_row, compute_revenue

VALID_ROW = {
    "Invoice": "500108", "StockCode": "22079", "Description": "RIBBON",
    "Quantity": "10", "InvoiceDate": "2010-03-04 12:41:00",
    "Price": "1.65", "Customer ID": "15358.0", "Country": "United Kingdom",
}



def test_parse_row_valid():
    sale = parse_row(VALID_ROW)
    assert sale.sales_qty == 10
    assert sale.unit_price == Decimal("1.65")


def test_parse_row_invalid_quantity():
    row = {**VALID_ROW, "Quantity": "abc"}
    with pytest.raises(ValidationError):
        parse_row(row)

def test_empty_customer_id_becomes_none():
    row = {**VALID_ROW, "Customer ID": ""}
    sale = parse_row(row)
    assert sale.customer_id is None

def test_cancelled_invoice_excluded():
    row = {**VALID_ROW, "Invoice" : "C500119"}
    sales = []
    sales.append(parse_row(row))
    revenue = compute_revenue(sales)
    assert "22079" not in revenue

def test_revenue_sums_same_sku():
    row1 = {**VALID_ROW, "Quantity" : "2"}
    row2 = {**VALID_ROW, "Quantity" : "3"}
    sales = []
    sales.append(parse_row(row1))
    sales.append(parse_row(row2))
    revenue = compute_revenue(sales)
    assert revenue["22079"] == Decimal("8.25")