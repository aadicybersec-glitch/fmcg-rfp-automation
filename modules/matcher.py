import sqlite3
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def get_db_connection():
    conn = sqlite3.connect("database/catalog.db")
    conn.row_factory = sqlite3.Row
    return conn

def check_certifications_match(requested_list, product_certs_str):
    """
    Checks if all requested certifications are present in the product's
    comma-separated certifications list. Case-insensitive.
    """
    if not requested_list:
        return True
    if not product_certs_str:
        return False
        
    product_certs = [c.strip().lower() for c in product_certs_str.split(",") if c.strip()]
    
    for req_cert in requested_list:
        if req_cert.lower() not in product_certs:
            return False
    return True

def find_best_match_local(rfp_item):
    """
    Performs a local, high-speed, zero-dependency hybrid search:
    1. Filter out candidate items that fail hard compliance (shelf life, certifications, lead time).
    2. Rank remaining candidate items using TF-IDF text similarity (sklearn).
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Fetch all catalog products
    cursor.execute("SELECT * FROM products")
    all_products = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    eligible_candidates = []
    
    # 1. Hard Constraints Filter
    for p in all_products:
        # Check shelf life (product must have >= requested)
        req_shelf = rfp_item.get("shelf_life_months")
        if req_shelf and p["shelf_life_months"] and p["shelf_life_months"] < req_shelf:
            continue
            
        # Check lead time (product must deliver in <= requested max lead time)
        req_lead = rfp_item.get("lead_time_days")
        if req_lead and p["lead_time_days"] and p["lead_time_days"] > req_lead:
            continue
            
        # Check certifications
        req_certs = rfp_item.get("certifications", [])
        if not check_certifications_match(req_certs, p["certifications"]):
            continue
            
        eligible_candidates.append(p)
        
    if not eligible_candidates:
        return None  # No products meet the criteria
        
    # 2. TF-IDF Semantic Similarity matching on eligible candidates
    query_text = f"{rfp_item['name_raw']} {rfp_item['specifications']}"
    
    candidate_texts = []
    for p in eligible_candidates:
        # Build index text combining Name, specifications summary and description
        text_corpus = f"{p['name']} {p['specification_summary']} {p['description']} {p['category']}"
        candidate_texts.append(text_corpus)
        
    # Add query text to the end for TF-IDF matrix computation
    corpus = candidate_texts + [query_text]
    
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(corpus)
    
    # Calculate similarity between all candidates (rows 0 to N-1) and the query (last row)
    similarities = cosine_similarity(tfidf_matrix[:-1], tfidf_matrix[-1])
    
    # Find the index of the highest similarity score
    best_index = int(np.argmax(similarities))
    best_score = float(similarities[best_index][0])
    
    return {
        "product": eligible_candidates[best_index],
        "score": round(best_score, 3)
    }
