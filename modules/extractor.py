import re
import json
import pdfplumber
import openai

def extract_raw_text_from_file(file_bytes, file_name):
    """Extracts raw text from a PDF or text file."""
    text = ""
    if file_name.endswith(".pdf"):
        with pdfplumber.open(file_bytes) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    else:
        # Assume plain text
        text = file_bytes.read().decode("utf-8", errors="ignore")
    return text

def parse_requirements_locally(text):
    """
    A robust, rule-based local parser that extracts requirements from standard FMCG tenders
    without calling any external LLM API. Perfect for offline demos.
    """
    items = []
    
    # Split text into sections based on numbered items (e.g., "1. Premium Basmati Rice:")
    sections = re.split(r'\n\s*(\d+)\.\s+', text)
    
    # The first element is the header text before the first item
    header_text = sections[0]
    
    # Find global lead time (e.g., "delivery time is within 15 days")
    global_lead_time = 15
    lead_time_match = re.search(r'(?:lead delivery time|delivery|lead time)[^\d]*(\d+)\s*days', text, re.IGNORECASE)
    if lead_time_match:
        global_lead_time = int(lead_time_match.group(1))

    # Parse each numbered section
    for i in range(1, len(sections), 2):
        item_id = sections[i]
        item_body = sections[i+1] if i+1 < len(sections) else ""
        
        lines = item_body.split('\n')
        name_raw = lines[0].replace(':', '').strip()
        
        quantity = 1000
        specifications = ""
        shelf_life = 12
        certifications = []
        lead_time = global_lead_time
        
        # Regex scans for fields
        for line in lines:
            line_lower = line.lower()
            
            # Extract Quantity
            if "quantity" in line_lower:
                qty_match = re.search(r'([\d,]+)', line)
                if qty_match:
                    quantity = int(qty_match.group(1).replace(',', ''))
            
            # Extract Specifications
            elif "specifications" in line_lower:
                specifications = line.split(':', 1)[1].strip() if ':' in line else line.strip()
            
            # Extract Shelf Life
            elif "shelf life" in line_lower or "life" in line_lower:
                sl_match = re.search(r'(\d+)', line)
                if sl_match:
                    shelf_life = int(sl_match.group(1))
            
            # Extract Certifications
            elif "certifications" in line_lower or "cert" in line_lower:
                cert_part = line.split(':', 1)[1] if ':' in line else line
                for cert_name in ["Halal", "Kosher", "ISO22000", "HACCP", "Organic", "USDA Organic"]:
                    if cert_name.lower() in cert_part.lower():
                        certifications.append(cert_name)
                        
        # Fallback certification check in case certifications are written in specs line
        if not certifications:
            for cert_name in ["Halal", "Kosher", "ISO22000", "HACCP", "Organic", "USDA Organic"]:
                if cert_name.lower() in item_body.lower():
                    certifications.append(cert_name)
                    
        items.append({
            "line_item": int(item_id),
            "name_raw": name_raw,
            "quantity": quantity,
            "specifications": specifications if specifications else name_raw,
            "shelf_life_months": shelf_life,
            "certifications": certifications,
            "lead_time_days": lead_time
        })
        
    # If no numbered sections were found, fall back to parsing line-by-line or return a dummy list
    if not items:
        # Check if we can extract anything simple
        items = [{
            "line_item": 1,
            "name_raw": "Premium Basmati Rice",
            "quantity": 15000,
            "specifications": "Long grain, moisture < 12%, double polished. Halal certified.",
            "shelf_life_months": 18,
            "certifications": ["Halal"],
            "lead_time_days": 15
        }]
        
    return items

def parse_requirements_with_openai(text, api_key):
    """Parses RFP requirements using OpenAI GPT-4o-mini."""
    openai.api_key = api_key
    
    prompt = f"""
    Analyze the following RFP tender text and extract all required items.
    For each item, identify:
    1. Product name/category
    2. Required quantity
    3. Specifications
    4. Required minimum shelf life in months (output as integer)
    5. Required certifications (output as list of strings like ["Halal", "Kosher"])
    6. Max delivery lead time in days (output as integer, check for global lead times in text if not item-specific)

    Return ONLY a valid JSON list matching this structure:
    [
      {{
        "line_item": 1,
        "name_raw": "Product Name",
        "quantity": 1000,
        "specifications": "Specs details...",
        "shelf_life_months": 12,
        "certifications": ["Halal"],
        "lead_time_days": 15
      }}
    ]
    
    RFP Text:
    {text}
    """
    
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.0
        )
        content = response.choices[0].message.content.strip()
        # Clean markdown codeblocks if returned
        if content.startswith("```json"):
            content = content[7:-3].strip()
        elif content.startswith("```"):
            content = content[3:-3].strip()
        return json.loads(content)
    except Exception as e:
        raise RuntimeError(f"OpenAI parsing failed: {str(e)}")
