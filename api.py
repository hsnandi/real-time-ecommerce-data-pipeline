# from fastapi import FastAPI
# from db import metrics_collection
# from db import transactions_collection

# app = FastAPI()


# @app.get("/metrics")
# def get_metrics():
#     metrics = metrics_collection.find_one({"_id": "current_metrics"}, {"_id": 0})
#     return metrics


# @app.get("/top-products")
# def get_top_products(limit: int = 10):
#     metrics = metrics_collection.find_one({"_id": "current_metrics"})
#     if not metrics or "products" not in metrics:
#         return {"top_products": []}

#     products = []
#     for product, data in metrics["products"].items():
#         products.append({
#             "product": product,
#             "quantity_sold": data["quantity_sold"],
#             "total_revenue": data["total_revenue"]
#         })

#     products = sorted(products, key=lambda x: x["quantity_sold"], reverse=True)

#     return {"top_products": products[:limit]}


# @app.get("/transactions")
# def get_transactions(category: str | None = None, limit: int = 50):
#     query = {}
#     if category:
#         query["category"] = category

#     cursor = (
#         transactions_collection
#         .find(query, {"_id": 0})
#         .sort("timestamp", -1)
#         .limit(limit)
#     )

#     transactions = list(cursor)

#     return {
#         "transactions": transactions,
#         "count": len(transactions)
#     }


from fastapi import FastAPI
from typing import Optional
from db import metrics_collection, transactions_collection

app = FastAPI(
    title="Real-Time E-Commerce Analytics API",
    description="APIs for real-time e-commerce metrics, transactions, and insights",
    version="1.0.0"
)

@app.get(
    "/metrics",
    summary="Get current aggregated metrics",
    description="Returns real-time aggregated metrics including revenue, transaction count, category-wise revenue, and top products."
)
def get_metrics():
    metrics = metrics_collection.find_one({"_id": "current_metrics"}, {"_id": 0})
    return metrics

@app.get(
    "/top-products",
    summary="Get top selling products",
    description="Returns products ranked by total quantity sold.",
)
def get_top_products(limit: int = 10):
    """
    - **limit**: Number of top products to return (default 10)
    """
    metrics = metrics_collection.find_one({"_id": "current_metrics"})
    if not metrics or "products" not in metrics:
        return {"top_products": []}

    products = [
        {
            "product": product,
            "quantity_sold": data["quantity_sold"],
            "total_revenue": data["total_revenue"]
        }
        for product, data in metrics["products"].items()
    ]

    products.sort(key=lambda x: x["quantity_sold"], reverse=True)

    return {"top_products": products[:limit]}


@app.get(
    "/transactions",
    summary="Get recent transactions",
    description="Returns recent transactions with optional category filter and result limit."
)
def get_transactions(
    category: Optional[str] = None,
    limit: int = 50
):
    """
    - **category**: Filter transactions by category (optional)
    - **limit**: Number of transactions to return (default 50)
    """
    query = {}
    if category:
        query["category"] = category

    cursor = (
        transactions_collection
        .find(query, {"_id": 0})
        .sort("timestamp", -1)
        .limit(limit)
    )

    transactions = list(cursor)

    return {
        "transactions": transactions,
        "count": len(transactions)
    }
