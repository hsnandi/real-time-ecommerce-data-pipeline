from collections import defaultdict
from datetime import datetime

class MetricsEngine:
    def __init__(self):
        self.total_revenue = 0
        self.total_transactions = 0
        self.revenue_by_category = defaultdict(int)

        # product -> {quantity, revenue}
        self.product_stats = defaultdict(lambda: {
            "quantity_sold": 0,
            "total_revenue": 0
        })

        self.last_updated = None

    def update(self, transaction: dict):
        revenue = transaction["price"] * transaction["quantity"]
        category = transaction["category"]
        product = transaction["product"]

        self.total_revenue += revenue
        self.total_transactions += 1
        self.revenue_by_category[category] += revenue

        self.product_stats[product]["quantity_sold"] += transaction["quantity"]
        self.product_stats[product]["total_revenue"] += revenue

        self.last_updated = datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%S")

    def get_top_products(self, limit=10):
        sorted_products = sorted(
            self.product_stats.items(),
            key=lambda x: x[1]["quantity_sold"],
            reverse=True
        )

        return [
            {
                "product": product,
                "quantity_sold": stats["quantity_sold"],
                "total_revenue": stats["total_revenue"]
            }
            for product, stats in sorted_products[:limit]
        ]
