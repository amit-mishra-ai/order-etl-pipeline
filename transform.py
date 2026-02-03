from logger import logger

def transform_orders(orders):
    logger.info("Starting transformation")

    clean_orders = []

    for row_num, order in enumerate(orders, start=2):
        try:
            amount = float(order["amount"])

            if amount <= 0:
                raise ValueError("Amount must be positive")

            if order["status"] != "DELIVERED":
                continue

            clean_orders.append({
                "order_id": order["order_id"],
                "order_date": order["order_date"],
                "customer_id": order["customer_id"],
                "amount": amount
            })

        except Exception as e:
            logger.warning(f"Row {row_num} skipped: {e}")

    logger.info(f"Clean records: {len(clean_orders)}")
    return clean_orders
