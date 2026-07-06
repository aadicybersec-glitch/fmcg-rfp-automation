import os
import sqlite3
import pandas as pd
import streamlit as st
import re

# Import custom modules
from modules.extractor import extract_raw_text_from_file, parse_requirements_locally, parse_requirements_with_openai
from modules.matcher import find_best_match_local
from modules.pricing import calculate_bid_pricing
from modules.exporter import generate_proposal_docx

# Page Configuration
st.set_page_config(
    page_title="FMCG RFP Response Automation",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Enterprise Aesthetics
st.markdown("""
<style>
    .reportview-container {
        background: #F8F9FA;
    }
    .main .block-container {
        padding-top: 2rem;
    }
    h1 {
        color: #2C3E50;
        font-family: 'Helvetica Neue', Arial, sans-serif;
        font-weight: 700;
    }
    h2, h3 {
        color: #34495E;
    }
    .stButton>button {
        background-color: #2C3E50;
        color: white;
        border-radius: 4px;
        font-weight: 500;
        border: none;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #1A252F;
        color: #18BC9C;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    .status-card {
        padding: 1.5rem;
        border-radius: 6px;
        background-color: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        border-left: 5px solid #2C3E50;
        margin-bottom: 1rem;
    }
    .metric-value {
        font-size: 24px;
        font-weight: bold;
        color: #2C3E50;
    }
</style>
""", unsafe_allow_html=True)

# Helper function to get DB items
def get_catalog_df():
    conn = sqlite3.connect("database/catalog.db")
    df = pd.read_sql_query("SELECT * FROM products", conn)
    conn.close()
    return df

# Main Title
st.title("📦 FMCG RFP Response Automation System")
st.markdown("---")

# Sidebar - Tech Stack and Credentials
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/proposal.png", width=80)
    st.header("System Controls")
    
    # LLM Settings (Optional Integration)
    st.subheader("AI Configuration")
    use_llm = st.checkbox("Enable OpenAI GPT Parsing", value=False)
    api_key = st.text_input("OpenAI API Key", type="password", placeholder="sk-...", disabled=not use_llm)
    
    st.markdown("---")
    st.subheader("System Tech Stack")
    st.markdown("""
    - **Frontend:** Streamlit Dashboard
    - **Extraction:** pdfplumber / Regex
    - **Matching:** SQLite / scikit-learn (TF-IDF)
    - **Pricing:** Rule-Based Engine
    - **Generation:** python-docx Word compiler
    """)

# Main Content Tabs
tab_catalog, tab_extract, tab_match, tab_pricing = st.tabs([
    "📋 Product Catalog", 
    "📂 RFP Ingestion & Extraction", 
    "🔍 Product Matching & Validation", 
    "💲 Pricing & Proposal Export"
])

# Initialize session state variables
if "rfp_text" not in st.session_state:
    st.session_state.rfp_text = ""
if "rfp_filename" not in st.session_state:
    st.session_state.rfp_filename = ""
if "extracted_requirements" not in st.session_state:
    st.session_state.extracted_requirements = []
if "matched_results" not in st.session_state:
    st.session_state.matched_results = []
if "rfp_reference" not in st.session_state:
    st.session_state.rfp_reference = "RFP-TENDER-2026"

# ----------------------------------------------------
# TAB 1: Product Catalog Viewer
# ----------------------------------------------------
with tab_catalog:
    st.header("Internal Product Catalog Database")
    st.markdown("This database reflects your verified inventory schema. The matching engine queries this data programmatically.")
    
    try:
        catalog_df = get_catalog_df()
        st.dataframe(
            catalog_df, 
            column_config={
                "product_id": "Product ID",
                "name": "Product Name",
                "category": "Category",
                "shelf_life_months": "Shelf Life (M)",
                "certifications": "Certifications Available",
                "unit_price": "Base Price ($)",
                "min_order_quantity": "MOQ",
                "stock_quantity": "Stock Qty",
                "lead_time_days": "Lead Time (Days)"
            },
            use_container_width=True,
            hide_index=True
        )
        
        # Display small catalog overview metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total SKU Count", len(catalog_df))
        with col2:
            st.metric("Unique Categories", len(catalog_df["category"].unique()))
        with col3:
            st.metric("Total Stock Units", f"{catalog_df['stock_quantity'].sum():,}")
            
    except Exception as e:
        st.error(f"Error loading product catalog database: {str(e)}")

# ----------------------------------------------------
# TAB 2: RFP Ingestion & Extraction
# ----------------------------------------------------
with tab_extract:
    st.header("RFP Document Ingestion")
    st.markdown("Upload a PDF tender or click the quick-demo button below to load the pre-configured sample tender file.")
    
    col_upload, col_demo = st.columns([3, 1])
    
    with col_upload:
        uploaded_file = st.file_uploader("Upload RFP File (.pdf, .txt)", type=["pdf", "txt"])
        
    with col_demo:
        st.write("")
        st.write("")
        load_sample = st.button("⚡ Load Sample Tender File")
        
    if load_sample:
        try:
            sample_path = "sample_rfp_tender.txt"
            if os.path.exists(sample_path):
                with open(sample_path, "r", encoding="utf-8") as f:
                    st.session_state.rfp_text = f.read()
                st.session_state.rfp_filename = "sample_rfp_tender.txt"
                st.session_state.rfp_reference = "RFP-FMCG-APAC-2026-004"
                st.success("Loaded sample RFP successfully!")
            else:
                st.error("Sample tender file 'sample_rfp_tender.txt' not found in root directory.")
        except Exception as e:
            st.error(f"Failed to load sample: {str(e)}")
            
    if uploaded_file is not None:
        try:
            st.session_state.rfp_text = extract_raw_text_from_file(uploaded_file, uploaded_file.name)
            st.session_state.rfp_filename = uploaded_file.name
            # Attempt to extract tender ID from filename or text
            ref_match = re.search(r'(RFP-[A-Za-z0-9-]+)', st.session_state.rfp_text)
            st.session_state.rfp_reference = ref_match.group(1) if ref_match else "RFP-UPLOAD-2026"
            st.success(f"Successfully uploaded and parsed: {uploaded_file.name}")
        except Exception as e:
            st.error(f"Failed to read file: {str(e)}")
            
    # Show text preview and trigger parsing
    if st.session_state.rfp_text:
        col_preview, col_action = st.columns([1, 1])
        
        with col_preview:
            st.subheader("Raw File Text Preview")
            st.text_area("File Contents", st.session_state.rfp_text, height=250, disabled=True)
            
        with col_action:
            st.subheader("Requirement Extraction")
            st.markdown("Convert the raw text into structured product requirements. You can choose to run it completely locally (rule-based) or via OpenAI.")
            
            st.session_state.rfp_reference = st.text_input("Tender Reference ID", st.session_state.rfp_reference)
            
            if st.button("🚀 Extract Structured Requirements"):
                with st.spinner("Analyzing text and mapping fields..."):
                    try:
                        if use_llm:
                            if not api_key:
                                st.warning("Please provide an OpenAI API key in the sidebar, or uncheck LLM option to parse locally.")
                            else:
                                st.session_state.extracted_requirements = parse_requirements_with_openai(st.session_state.rfp_text, api_key)
                                st.success("Extraction complete via GPT-4o-mini!")
                        else:
                            st.session_state.extracted_requirements = parse_requirements_locally(st.session_state.rfp_text)
                            st.success("Extraction complete using Local Parser!")
                    except Exception as e:
                        st.error(f"Parsing failed: {str(e)}")
                        
        if st.session_state.extracted_requirements:
            st.markdown("---")
            st.subheader("📋 Verify Extracted Requirements (Human-in-the-Loop)")
            st.markdown("Review and edit the quantities, certifications, or parameters below. The matching engine will use the values inside this table.")
            
            # Display editable data editor
            edited_requirements = st.data_editor(
                st.session_state.extracted_requirements,
                num_rows="dynamic",
                key="req_editor",
                use_container_width=True
            )
            st.session_state.extracted_requirements = edited_requirements

# ----------------------------------------------------
# TAB 3: Product Matching & Validation
# ----------------------------------------------------
with tab_match:
    st.header("Compliance Matching Engine")
    st.markdown("Matches the extracted requirements against the catalog using hard filters (Certifications, Shelf Life) and semantic ranking.")
    
    if not st.session_state.extracted_requirements:
        st.info("Please extract requirements under the 'RFP Ingestion & Extraction' tab first.")
    else:
        if st.button("🔍 Match Catalog Items & Verify Compliance"):
            matched_items = []
            
            with st.spinner("Querying catalog database..."):
                for req in st.session_state.extracted_requirements:
                    match_result = find_best_match_local(req)
                    
                    if match_result:
                        matched_items.append({
                            "line_item": req["line_item"],
                            "name_raw": req["name_raw"],
                            "quantity": req["quantity"],
                            "shelf_life_months": req["shelf_life_months"],
                            "certifications": req["certifications"],
                            "product": match_result["product"],
                            "score": match_result["score"],
                            "status": "✅ Compliant Match"
                        })
                    else:
                        matched_items.append({
                            "line_item": req["line_item"],
                            "name_raw": req["name_raw"],
                            "quantity": req["quantity"],
                            "shelf_life_months": req["shelf_life_months"],
                            "certifications": req["certifications"],
                            "product": None,
                            "score": 0.0,
                            "status": "❌ Non-Compliant / No Match Found"
                        })
                        
                st.session_state.matched_results = matched_items
                st.success("Matching and compliance audit complete!")
                
        if st.session_state.matched_results:
            st.subheader("Catalog Match Audit Matrix")
            
            # Format results for visual summary
            summary_rows = []
            for item in st.session_state.matched_results:
                prod = item["product"]
                summary_rows.append({
                    "Line Item": item["line_item"],
                    "RFP Requested Item": item["name_raw"],
                    "Matched Catalog Name": prod["name"] if prod else "No Compliant Match",
                    "SKU Code": prod["product_id"] if prod else "N/A",
                    "Similarity Score": item["score"],
                    "Req Shelf Life (M)": item["shelf_life_months"],
                    "Catalog Shelf Life (M)": prod["shelf_life_months"] if prod else "N/A",
                    "Req Certifications": ", ".join(item["certifications"]),
                    "Catalog Certifications": prod["certifications"] if prod else "N/A",
                    "Status": item["status"]
                })
                
            st.dataframe(pd.DataFrame(summary_rows), use_container_width=True, hide_index=True)

# ----------------------------------------------------
# TAB 4: Pricing & Proposal Export
# ----------------------------------------------------
with tab_pricing:
    st.header("Financial Calculator & Document Generation")
    
    if not st.session_state.matched_results:
        st.info("Please run product matching under the 'Product Matching & Validation' tab first.")
    else:
        # User settings for pricing adjustments
        st.subheader("Commercial Margin Settings")
        col_m1, col_m2 = st.columns(2)
        with col_m1:
            profit_margin = st.slider("Target Gross Profit Margin (%)", min_value=0.0, max_value=50.0, value=15.0, step=1.0)
        with col_m2:
            logistics_fee = st.slider("Logistics Surcharge Surcharge ($ per unit)", min_value=0.0, max_value=1.0, value=0.05, step=0.01)
            
        # Re-calculate pricing based on sliders
        final_proposal_items = []
        pricing_breakdowns = []
        
        for item in st.session_state.matched_results:
            prod = item["product"]
            if prod:
                # Run deterministic calculator
                pricing = calculate_bid_pricing(
                    catalog_price=prod["unit_price"],
                    quantity=item["quantity"],
                    requested_certs=item["certifications"],
                    markup_margin_percent=profit_margin
                )
                
                # Override default logistics surcharge in pricing calculation
                pricing["logistics_surcharge"] = logistics_fee
                # Recalculate based on custom logistics fee
                unit_cost = prod["unit_price"] + pricing["certification_surcharge"] + logistics_fee
                unit_price = unit_cost * (1.0 + (profit_margin / 100.0))
                final_unit_price = unit_price * (1.0 - pricing["volume_discount_rate"])
                pricing["final_unit_price"] = round(final_unit_price, 3)
                pricing["total_bid_value"] = round(final_unit_price * item["quantity"], 2)
                
                final_proposal_items.append({
                    "line_item": item["line_item"],
                    "name_raw": item["name_raw"],
                    "quantity": item["quantity"],
                    "shelf_life_months": item["shelf_life_months"],
                    "certifications": item["certifications"],
                    "product": prod,
                    "pricing": pricing
                })
                
                pricing_breakdowns.append({
                    "Line Item": item["line_item"],
                    "Product Name": prod["name"],
                    "Quantity": f"{item['quantity']:,}",
                    "Base Catalog Cost ($)": pricing["base_catalog_price"],
                    "Cert Surcharges ($)": pricing["certification_surcharge"],
                    "Logistics Surcharge ($)": pricing["logistics_surcharge"],
                    "Applied Margin (%)": f"{pricing['markup_margin_percent']}%",
                    "Volume Discount": f"{int(pricing['volume_discount_rate']*100)}%",
                    "Final Bid Unit Price ($)": f"${pricing['final_unit_price']:.2f}",
                    "Total Bid Price ($)": f"${pricing['total_bid_value']:.2f}"
                })
                
        # Display pricing table
        st.subheader("Bid Commercial Summary Matrix")
        st.dataframe(pd.DataFrame(pricing_breakdowns), use_container_width=True, hide_index=True)
        
        # Display Totals Card
        total_contract_value = sum(item["pricing"]["total_bid_value"] for item in final_proposal_items)
        st.markdown(f"""
        <div class="status-card">
            <p style="margin:0; font-size:14px; color:#7F8C8D;">Total Estimated Proposal Bid Value</p>
            <div class="metric-value">${total_contract_value:,.2f} USD</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Proposal generation and download
        st.markdown("---")
        st.subheader("Generate Proposal Document")
        st.markdown("Compile matched items, verified specifications, calculations, and margins into a structured Microsoft Word format.")
        
        output_file_name = f"Proposal_Response_{st.session_state.rfp_reference}.docx"
        
        if st.button("📄 Generate and Compile MS Word Proposal"):
            with st.spinner("Assembling proposal sections..."):
                try:
                    generate_proposal_docx(
                        rfp_ref=st.session_state.rfp_reference,
                        matched_items=final_proposal_items,
                        output_path=output_file_name
                    )
                    st.success(f"Proposal successfully compiled: {output_file_name}")
                    
                    # Provide download link
                    with open(output_file_name, "rb") as f:
                        file_bytes = f.read()
                        
                    st.download_button(
                        label="⬇️ Download MS Word Proposal Document",
                        data=file_bytes,
                        file_name=output_file_name,
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                    )
                except Exception as e:
                    st.error(f"Failed to generate document: {str(e)}")
