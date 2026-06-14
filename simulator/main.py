import random
import time
import json
from datetime import datetime, timezone

# 1000 fake users
USERS = [f"U_{i:04d}" for i in range(1000)]

# Products our fake store sells
PRODUCTS = [
    {"id": "P_NIKE_01",   "name": "Nike Air Max",     "category": "footwear",     "sub": "sports_shoes",  "price": 4999},
    {"id": "P_SHIRT_01",  "name": "Formal Shirt",     "category": "clothing",     "sub": "mens_shirts",   "price": 1299},
    {"id": "P_PHONE_01",  "name": "OnePlus 12",       "category": "electronics",  "sub": "smartphones",   "price": 59999},
    {"id": "P_BOOK_01",   "name": "Atomic Habits",    "category": "books",        "sub": "self_help",     "price": 399},
    {"id": "P_WATCH_01",  "name": "Noise Watch",      "category": "electronics",  "sub": "smartwatches",  "price": 2999},
    {"id": "P_KURTA_01",  "name": "Cotton Kurta",     "category": "clothing",     "sub": "ethnic_wear",   "price": 899},
]

# Event types with realistic probability weights
# Most actions are views, few are purchases
EVENT_TYPES   = ["product_view", "add_to_cart", "purchase", "session_end"]
EVENT_WEIGHTS = [0.60,           0.20,          0.10,       0.10]

def generate_event():
    user    = random.choice(USERS)
    product = random.choice(PRODUCTS)
    etype   = random.choices(EVENT_TYPES, weights=EVENT_WEIGHTS)[0]

    return {
        "event_id":    f"E_{random.randint(10000, 99999)}",
        "user_id":     user,
        "event_type":  etype,
        "product_id":  product["id"],
        "category":    product["category"],
        "sub_category":product["sub"],
        "price":       product["price"],
        "session_id":  f"S_{random.randint(100, 9999)}",
        "timestamp":   datetime.now(timezone.utc).isoformat()
    }

if __name__ == "__main__":
    print("=" * 55)
    print("  ShopLens Simulator — Starting")
    print("  1000 users | ~50 events/sec")
    print("=" * 55)

    count = 0
    while True:
        event = generate_event()
        count += 1
        # Pretty print to terminal so you can see it working
        print(
            f"[{count:05d}] "
            f"{event['user_id']} → "
            f"{event['event_type']:<15} → "
            f"{event['category']:<15} "
            f"₹{event['price']}"
        )
        time.sleep(0.02)  # 50 events per second
7