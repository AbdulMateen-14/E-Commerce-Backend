1. Project Overview

This project implements a backend for an e-commerce marketplace (similar to Amazon) using FastAPI and MongoDB.
The backend handles product listings, user orders, and reviews with search features including keyword, similarity, and hybrid ranking.

2. Features Implemented

 APIs
 Keyword Search using MongoDB Full-Text Index
 Similarity Search using Python’s SequenceMatcher
 Hybrid Ranking combining similarity, price closeness, and popularity
 Aggregation pipeline to find top products by category
 Optimized with indexes for performance

3. MongoDB Collections
    users:
        name, email, location, purchase_history (Independent)

    products:
        name, description, category, price, brand, rating, stock, popularity, created_at (Indepenedent)
    
    orders:
        user_id, products (list of product_id, quantity, price), total_cost, timestamp (Embedded + Refernce)

    reviews:
        user_id, product_id, rating, review_text, review_date (Reference)
    
    categories:  
        name, description

4. Indexes Used:
   // Full-text keyword search on product fields
db.products.createIndex(
  { name: "text", description: "text", tags: "text", brand: "text" },
  { name: "product_text_idx", default_language: "english" }
);

// Compound index for price filters + category
db.products.createIndex({ category: 1, price: 1 }, { name: "category_price_idx" });

// Index for popularity sorting
db.products.createIndex({ purchase_count: -1 }, { name: "popularity_idx" });

// Orders: index on created_at for time-range analytics
db.orders.createIndex({ created_at: -1 }, { name: "orders_created_idx" });

// Reviews: index to fetch product reviews fast (and sort by time)
db.reviews.createIndex({ product_id: 1, created_at: -1 }, { name: "product_reviews_idx" });

// Optional: index to support hybrid ranking lookups (price + purchase_count)
db.products.createIndex({ price: 1, purchase_count: -1 }, { name: "price_popularity_idx" });

5. API Endpoints:

    . /products/search
    . /products/similarity
    . /products/hybrid
    . /products/{product_id}/reviews
    . /users/{user_id}/orders
    . /orders/{order_id}

6. Dataset
    The MongoDB database was seeded using JSON data files for:

        users.json
        products.json
        orders.json
        reviews.json

        categories.json
