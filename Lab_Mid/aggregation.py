
from database import orders_col, products_col
from datetime import datetime, timedelta

last_month = datetime.now() - timedelta(days=30)

pipeline = [
    {"$match": {"timestamp": {"$gte": last_month}}},
    {"$unwind": "$products"},
    {"$group": {"_id": "$products.product_id", "count": {"$sum": 1}}},
    {"$sort": {"count": -1}},
    {"$limit": 5},
    {"$lookup": {
        "from": "products",
        "localField": "_id",
        "foreignField": "_id",
        "as": "product_info"
    }},
    {"$unwind": "$product_info"},
    {"$group": {
        "_id": "$product_info.category",
        "top_products": {"$push": "$product_info.name"}
    }}
]

result = list(orders_col.aggregate(pipeline))
for r in result:
    print(r)
