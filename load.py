import csv
from logger import logger

def load_orders(file_path, orders):
    logger.info("Starting load")

    with open(file_path, "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["order_id", "order_date", "customer_id", "amount"]
        )
        writer.writeheader()
        writer.writerows(orders)

    logger.info("Load completed")
