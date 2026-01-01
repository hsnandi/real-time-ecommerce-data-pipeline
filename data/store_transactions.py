from datetime import datetime
from db import transactions_collection


def store_transaction(transaction: dict):
    """
    Stores a single validated transaction into MongoDB
    """
    transaction["revenue"] = transaction["price"] * transaction["quantity"]
    transaction["processed_at"] = datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%S")

    result = transactions_collection.insert_one(transaction)

    print("Stored transaction:", transaction["transaction_id"])
    return result.inserted_id
