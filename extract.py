import csv
from logger import logger

def extract_orders(file_path):
    logger.info("Starting extraction")

    orders = []
    with open(file_path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            orders.append(row)

    logger.info(f"Extracted {len(orders)} rows")
    return orders
