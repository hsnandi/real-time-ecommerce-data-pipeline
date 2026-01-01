from datetime import datetime

REQUIRED_FIELDS = {
    "transaction_id",
    "product",
    "category",
    "price",
    "quantity",
    "timestamp"
}

seen_transaction_ids = set()


def validate_transaction(transaction: dict):
    # 1. Required fields check
    missing_fields = REQUIRED_FIELDS - transaction.keys()
    if missing_fields:
        return False, f"Missing fields: {missing_fields}"

    # 2. Price validation
    if transaction["price"] <= 0:
        return False, "Price must be greater than 0"

    # 3. Quantity validation
    if transaction["quantity"] < 1:
        return False, "Quantity must be >= 1"

    # 4. Timestamp validation
    try:
        datetime.fromisoformat(transaction["timestamp"])
    except ValueError:
        return False, "Invalid timestamp format"

    # 5. Unique transaction_id check
    txn_id = transaction["transaction_id"]
    if txn_id in seen_transaction_ids:
        return False, "Duplicate transaction_id"

    seen_transaction_ids.add(txn_id)

    return True, transaction
