import time
import random
from faker import Faker
from datetime import datetime

fake = Faker()

CATEGORIES = {
    "Electronics": ["Laptop", "Phone", "Headphones", "Monitor"],
    "Fashion": ["T-Shirt", "Jeans", "Shoes"],
    "Books": ["Novel", "Comics", "Biography"],
    "Home & Kitchen": ["Mixer", "Toaster", "Cookware"]
}

def transaction_stream():
    txn_count = 1

    while True:
        category = random.choice(list(CATEGORIES.keys()))
        product = random.choice(CATEGORIES[category])

        transaction = {
            "transaction_id": f"TXN{txn_count:04d}",
            "product": product,
            "category": category,
            "price": random.randint(-1000, 80000),
            "quantity": random.randint(-2, 5),
            "timestamp": datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%S")
        }

        # Inject invalid timestamp sometimes
        if random.random() < 0.1:
            transaction["timestamp"] = "invalid-timestamp"

        # Remove a field sometimes
        if random.random() < 0.1:
            transaction.pop("price")


        yield transaction
        txn_count += 1
        time.sleep(2)
