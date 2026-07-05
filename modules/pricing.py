def calculate_bid_pricing(catalog_price, quantity, requested_certs, markup_margin_percent=15.0):
    """
    Completely deterministic, rule-based pricing calculator.
    Formula: Unit Price = (Base Catalog Price + Surcharges + Logistics) * (1 + markup_margin_percent) * (1 - volume_discount)
    """
    base_cost = float(catalog_price)
    
    # Certification testing surcharge per unit
    certification_surcharge = 0.0
    for cert in requested_certs:
        cert_lower = cert.lower()
        if "halal" in cert_lower:
            certification_surcharge += 0.02  # $0.02 extra per unit
        elif "kosher" in cert_lower:
            certification_surcharge += 0.03  # $0.03 extra per unit
        elif "iso22000" in cert_lower or "fssc22000" in cert_lower:
            certification_surcharge += 0.04  # $0.04 extra per unit
            
    # Logistics handling surcharge
    logistics_surcharge = 0.05  # flat $0.05 per unit base logistics cost
    
    # Raw unit cost before profit margin
    unit_cost_raw = base_cost + certification_surcharge + logistics_surcharge
    
    # Profit margin multiplier
    margin_multiplier = 1.0 + (float(markup_margin_percent) / 100.0)
    unit_price_with_margin = unit_cost_raw * margin_multiplier
    
    # Volume-based discount tier
    volume_discount_rate = 0.0
    if quantity >= 10000:
        volume_discount_rate = 0.05  # 5% discount for 10k+ items
    elif quantity >= 5000:
        volume_discount_rate = 0.02  # 2% discount for 5k+ items
        
    final_unit_price = unit_price_with_margin * (1.0 - volume_discount_rate)
    total_bid_value = final_unit_price * quantity
    
    return {
        "base_catalog_price": round(base_cost, 2),
        "certification_surcharge": round(certification_surcharge, 3),
        "logistics_surcharge": round(logistics_surcharge, 3),
        "markup_margin_percent": float(markup_margin_percent),
        "volume_discount_rate": round(volume_discount_rate, 2),
        "final_unit_price": round(final_unit_price, 3),
        "total_bid_value": round(total_bid_value, 2)
    }
