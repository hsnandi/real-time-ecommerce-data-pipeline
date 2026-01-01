from datetime import datetime
from db import metrics_collection


def update_metrics(transaction: dict):
    revenue = transaction["price"] * transaction["quantity"]
    category = transaction["category"]
    product = transaction["product"]
    quantity = transaction["quantity"]

    metrics_collection.update_one(
        {"_id": "current_metrics"},
        {
            "$inc": {
                "total_revenue": revenue,
                "total_transactions": 1,
                f"revenue_by_category.{category}": revenue,
                f"products.{product}.quantity_sold": quantity,
                f"products.{product}.total_revenue": revenue
            },
            "$set": {
                "last_updated": datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%S")
            }
        },
        upsert=True
    )

    print("Metrics updated for:", transaction["transaction_id"])
