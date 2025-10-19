from fastapi import APIRouter, Query
from database import products_col
from bson import ObjectId
from difflib import SequenceMatcher
from typing import List

router = APIRouter()

# Keyword Search
@router.get("/products/search")
def search_products(query: str = Query(...)):
    products = list(products_col.find({"$text": {"$search": query}}))
    for p in products:
        p["_id"] = str(p["_id"])
    return {"results": products}

# Similarity Search
@router.get("/products/similarity")
def similarity_search(query: str):
    all_products = list(products_col.find())
    results = []

    for prod in all_products:
        score = SequenceMatcher(None, query.lower(), prod["name"].lower()).ratio()
        if score > 0.4:
            prod["_id"] = str(prod["_id"])
            prod["similarity_score"] = round(score, 2)
            results.append(prod)

    results.sort(key=lambda x: x["similarity_score"], reverse=True)
    return {"results": results[:10]}

# Hybrid Search
@router.get("/products/hybrid")
def hybrid_search(query: str, budget: float = 1000.0):
    all_products = list(products_col.find())
    results = []

    for prod in all_products:
        sim = SequenceMatcher(None, query.lower(), prod["name"].lower()).ratio()
        price_score = 1 - abs(prod["price"] - budget) / budget
        pop_score = min(prod.get("popularity", 0) / 500, 1)

        hybrid_score = (0.4 * sim) + (0.4 * price_score) + (0.2 * pop_score)
        prod["_id"] = str(prod["_id"])
        prod["hybrid_score"] = round(hybrid_score, 2)
        results.append(prod)

    results.sort(key=lambda x: x["hybrid_score"], reverse=True)
    return {"results": results[:10]}
