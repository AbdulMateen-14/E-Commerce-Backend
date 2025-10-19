from fastapi import APIRouter, HTTPException
from database import reviews_col
from bson import ObjectId
from bson.json_util import dumps
import json

router = APIRouter()

@router.get("/products/{product_id}/reviews")
def get_reviews(product_id: str):
    try:
        obj_id = ObjectId(product_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid product ID format")
    reviews = list(reviews_col.find({"product_id": obj_id}))

    return json.loads(dumps(reviews))
