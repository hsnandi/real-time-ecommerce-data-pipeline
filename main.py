from stream import transaction_stream
from validator import validate_transaction
from data.store_transactions import store_transaction
from data.update_metrics import update_metrics
import logging

logging.basicConfig(
    filename="invalid_transactions.log",
    level=logging.WARNING,
    format="%(asctime)s | %(message)s"
)

def run_pipeline():
    """
    Main real-time e-commerce data pipeline
    """
    for transaction in transaction_stream():
        is_valid, result = validate_transaction(transaction)

        if not is_valid:
            logging.warning(
                f"Rejected Transaction: {transaction} | Reason: {result}"
            )
            continue

        store_transaction(transaction)
        update_metrics(transaction)


if __name__ == "__main__":
    print("Starting Real-Time E-Commerce Data Pipeline...")
    run_pipeline()
