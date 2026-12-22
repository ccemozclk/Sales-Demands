import csv
import logging
import pydantic


def load_sale_alt(path):
    sales = []
    with open(path, mode= 'r', newline='') as file:
        datareader = csv.DictReader(file, delimiter= ',')
        for row in datareader:
            try:
                sales = [parse_row(row)]
            except Exception as e:    
                logging.warning(f"An Error Occured ! {e}")
    return sales