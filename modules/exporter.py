import os
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, hex_color):
    """Sets background color of a table cell."""
    shading_xml = f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>'
    cell._tc.get_or_add_tcPr().append(parse_xml(shading_xml))

def generate_proposal_docx(rfp_ref, matched_items, output_path="proposal_response.docx"):
    """
    Generates a professionally styled MS Word proposal response document.
    """
    doc = Document()
    
    # 1. Document Title Section
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_run = title_p.add_run("COMMERCIAL & TECHNICAL BID PROPOSAL")
    title_run.bold = True
    title_run.font.name = "Arial"
    title_run.font.size = Pt(18)
    title_run.font.color.rgb = RGBColor(44, 62, 80) # Dark Blue
    
    subtitle_p = doc.add_paragraph()
    subtitle_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub_run = subtitle_p.add_run(f"Tender Reference: {rfp_ref}\nGenerated on behalf of FMCG Solutions Corp.")
    sub_run.italic = True
    sub_run.font.name = "Arial"
    sub_run.font.size = Pt(11)
    
    # Divider line
    doc.add_paragraph("_" * 60).alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph() # Spacing
    
    # 2. Cover Letter Section
    doc.add_heading("1. Executive Summary", level=1)
    letter_p = doc.add_paragraph()
    letter_p.add_run(
        f"We are pleased to submit our formal response to RFP tender {rfp_ref}. "
        "Our team has carefully evaluated the requested ingredient quantities and regulatory requirements. "
        "We guarantee that all matched products strictly adhere to the technical specifications, "
        "minimum shelf-life parameters, and certifications demanded in the bid document."
    )
    
    # 3. Product Match & Pricing Matrix Section
    doc.add_heading("2. Product Compliance & Commercial Matrix", level=1)
    doc.add_paragraph("The following table outlines our offered products, verified compliance criteria, and calculated unit bids (in USD):")
    
    # Create Table: 7 columns
    table = doc.add_table(rows=1, cols=7)
    table.style = 'Table Grid'
    
    hdr_cells = table.rows[0].cells
    headers = [
        "Item #", 
        "Requested Item", 
        "Matched Product SKU", 
        "Quantity", 
        "Unit Bid Price", 
        "Total Value", 
        "Certifications Match"
    ]
    
    for i, header_text in enumerate(headers):
        hdr_cells[i].text = header_text
        hdr_cells[i].paragraphs[0].runs[0].font.bold = True
        hdr_cells[i].paragraphs[0].runs[0].font.name = "Arial"
        hdr_cells[i].paragraphs[0].runs[0].font.size = Pt(10)
        set_cell_background(hdr_cells[i], "2C3E50") # Deep Blue Header
        hdr_cells[i].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255) # White Text
        
    # Fill data
    for item in matched_items:
        row_cells = table.add_row().cells
        
        # Formulate values
        item_id = str(item.get('line_item', ''))
        req_name = str(item.get('name_raw', ''))
        
        product_info = item.get('product')
        if product_info:
            matched_sku = f"{product_info['name']} ({product_info['product_id']})"
            cert_match = product_info['certifications']
        else:
            matched_sku = "No Compliant Match"
            cert_match = "N/A"
            
        qty = f"{item.get('quantity', 0):,}"
        
        pricing = item.get('pricing', {})
        unit_price = f"${pricing.get('final_unit_price', 0.0):.2f}"
        total_price = f"${pricing.get('total_bid_value', 0.0):.2f}"
        
        row_cells[0].text = item_id
        row_cells[1].text = req_name
        row_cells[2].text = matched_sku
        row_cells[3].text = qty
        row_cells[4].text = unit_price
        row_cells[5].text = total_price
        row_cells[6].text = cert_match
        
        # Style row text
        for cell in row_cells:
            cell.paragraphs[0].runs[0].font.name = "Arial"
            cell.paragraphs[0].runs[0].font.size = Pt(9.5)
            
    doc.add_paragraph() # Spacing
    
    # 4. Detailed Specification Checks
    doc.add_heading("3. Technical Specifications Checklist", level=1)
    for item in matched_items:
        product_info = item.get('product')
        if not product_info:
            continue
        p_desc = doc.add_paragraph()
        p_desc.add_run(f"• Line Item {item['line_item']} ({product_info['name']}): ").bold = True
        p_desc.add_run(
            f"Required shelf life was {item.get('shelf_life_months', 'N/A')} months; Offered shelf life is {product_info.get('shelf_life_months', 'N/A')} months. "
            f"Specifications met: {product_info.get('specification_summary', 'N/A')}"
        )
        
    doc.add_paragraph() # Spacing
    
    # 5. Terms & Conditions
    doc.add_heading("4. Terms & Conditions", level=1)
    tc_p = doc.add_paragraph()
    tc_p.add_run(
        "1. Price Validity: This proposal and associated unit prices remain valid for 60 calendar days from submission.\n"
        "2. Deliveries: Lead times are based on the matching product specifications, starting upon receipt of Purchase Order (PO).\n"
        "3. Standards: All food products comply with strict international regulatory standards and local customs guidelines."
    )
    
    # Save file
    doc.save(output_path)
    return output_path
