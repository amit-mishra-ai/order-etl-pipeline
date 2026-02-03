from extract import extract_orders
from transform import transform_orders
from load import load_orders
from config import RAW_FILE_PATH, CLEAN_FILE_PATH
from logger import logger

def run_pipeline():
    logger.info("Pipeline started")

    raw_orders = extract_orders(RAW_FILE_PATH)
    clean_orders = transform_orders(raw_orders)
    load_orders(CLEAN_FILE_PATH, clean_orders)

    logger.info("Pipeline finished successfully")

if __name__ == "__main__":  
    run_pipeline()
