import os
import html
import re
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas

class SinglePageCanvas(canvas.Canvas):
    """
    Custom single-page canvas for exact header/footer rendering and page-budget enforcement.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.pages_count = 0

    def showPage(self):
        self.pages_count += 1
        self.draw_decorations()
        super().showPage()

    def draw_decorations(self):
        self.saveState()
        
        # Color Palette
        c_primary = colors.HexColor("#0F172A")    # Dark Slate
        c_gold = colors.HexColor("#D97706")       # Amber/Gold accent
        c_border = colors.HexColor("#CBD5E1")     # Slate 300
        c_text = colors.HexColor("#64748B")       # Slate 500
        
        # ---------------- Top Accent Bar ----------------
        self.setFillColor(c_primary)
        self.rect(0, 786, 612, 6, fill=True, stroke=False)
        self.setFillColor(c_gold)
        self.rect(0, 782, 612, 4, fill=True, stroke=False)
        
        # ---------------- Footer Bar ----------------
        self.setStrokeColor(c_border)
        self.setLineWidth(0.75)
        self.line(36, 36, 576, 36)
        
        self.setFont("Helvetica-Bold", 8)
        self.setFillColor(c_primary)
        self.drawString(36, 24, "APPARELS VILLAGE LIMITED (AVL) GROUP")
        
        self.setFont("Helvetica", 8)
        self.setFillColor(c_text)
        self.drawString(245, 24, "Official Client & Sourcing Brief | Confidential")
        
        self.setFont("Helvetica-Bold", 8)
        self.setFillColor(c_gold)
        self.drawRightString(576, 24, "www.avl.com.bd")
        
        self.restoreState()

def p(text, style_name="Body", bold_prefix=None):
    """Utility to escape and render paragraphs cleanly."""
    escaped = html.escape(str(text))
    escaped = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', escaped)
    escaped = re.sub(r'`(.*?)`', r'<font face="Courier" color="#0F172A"><b>\1</b></font>', escaped)
    if bold_prefix:
        escaped = f"<b>{html.escape(bold_prefix)}</b> {escaped}"
    return Paragraph(escaped, style_name)

def build_pdf(filename="AVL_Client_Executive_Brief.pdf"):
    # Letter size: 612 x 792 pt
    # Margins: 36 pt (0.5 inch) top/bottom/left/right -> Printable height = 720 pt, width = 540 pt
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=36,
        rightMargin=36,
        topMargin=20,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()
    
    # Custom Color Palette
    c_primary = colors.HexColor("#0F172A")     # Deep Slate / Navy
    c_navy = colors.HexColor("#1E3A8A")        # Royal Navy
    c_teal = colors.HexColor("#0D9488")        # Teal Accent
    c_dark = colors.HexColor("#1E293B")        # Charcoal Text
    c_light_bg = colors.HexColor("#F8FAFC")    # Background card fill
    c_accent_bg = colors.HexColor("#F0FDF4")   # Soft Emerald Tint
    c_border = colors.HexColor("#E2E8F0")      # Divider border

    # Define precise Typography Styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=21,
        textColor=c_primary,
        spaceAfter=2
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=13,
        textColor=c_teal,
        spaceAfter=6
    )

    meta_style = ParagraphStyle(
        'MetaText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=11,
        textColor=c_dark
    )

    sec_heading = ParagraphStyle(
        'SecHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=12,
        textColor=c_primary,
        spaceBefore=0,
        spaceAfter=4
    )

    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.5,
        leading=10,
        textColor=c_dark
    )

    bold_body = ParagraphStyle(
        'BoldBody',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7.5,
        leading=10,
        textColor=c_primary
    )

    table_header = ParagraphStyle(
        'THeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7.5,
        leading=9,
        textColor=colors.white
    )

    table_cell = ParagraphStyle(
        'TCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7,
        leading=9,
        textColor=c_dark
    )
    
    table_cell_bold = ParagraphStyle(
        'TCellBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7,
        leading=9,
        textColor=c_primary
    )

    story = []

    # ---------------- HEADER BLOCK ----------------
    header_data = [
        [
            Paragraph("APPARELS VILLAGE LIMITED (AVL) GROUP", title_style),
            Paragraph("<b>Sourcing Inquiry & Orders</b><br/><font size=7 color='#0D9488'>avl@faiyaz-group.com</font>", ParagraphStyle('HRight', parent=styles['Normal'], fontName='Helvetica', fontSize=8, leading=10, alignment=2, textColor=c_primary))
        ],
        [
            Paragraph("<b>INTELLIGENT CLIENT COMMUNICATION & PRODUCTION CAPABILITIES BRIEF</b>", subtitle_style),
            Paragraph("<font size=7 color='#64748B'>Savar, Dhaka, Bangladesh | Major Concern of Faiyaz Group</font>", ParagraphStyle('HRight2', parent=styles['Normal'], fontName='Helvetica', fontSize=7, leading=9, alignment=2))
        ]
    ]
    
    header_table = Table(header_data, colWidths=[360, 180])
    header_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(header_table)
    story.append(Spacer(1, 4))
    story.append(HRFlowable(width="100%", thickness=1, color=c_teal, spaceAfter=6, spaceBefore=2))

    # ---------------- SECTION 1: REAL-WORLD PROBLEMS SOLVED FOR CLIENTS ----------------
    story.append(Paragraph("1. REAL-WORLD PROBLEMS SOLVED FOR GLOBAL B2B BUYERS", sec_heading))
    
    prob_data = [
        [
            Paragraph("<b>1. Eliminates Sourcing Time-Zone Delays (24/7 Instant Response)</b><br/>"
                      "Global apparel buyers (ZARA, Celio, C&A, Bestseller, Kohl's) receive instant, round-the-clock answers regarding factory capacities, floor space, lead times, and order MOQs without waiting for manual email responses across time zones.", body_style),
            Paragraph("<b>2. Instant Compliance & ESG Credential Audit</b><br/>"
                      "Automates verification of complex social, ethical, and environmental standards (BSCI, SEDEX, OEKO-TEX, GOTS, ZDHC). Buyers verify factory compliance instantly during initial order evaluation.", body_style)
        ],
        [
            Paragraph("<b>3. Zero-Hallucination Verified Data (RAG AI Engine)</b><br/>"
                      "Unlike standard un-grounded AI, AVL's Retrieval-Augmented Generation (RAG) system queries live indexed database chunks. Every response regarding fabric GSM, dyeing capacity, or certifications is 100% accurate.", body_style),
            Paragraph("<b>4. Real-Time Knowledge Sync via Automated Web Crawler</b><br/>"
                      "An integrated scraping engine periodically crawls <b>avl.com.bd</b> and updates vector embeddings (<b>text-embedding-3-small</b>). Client inquiries always receive newly updated catalog specs and capacity expansions.", body_style)
        ]
    ]

    prob_table = Table(prob_data, colWidths=[264, 264])
    prob_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,0), c_light_bg),
        ('BACKGROUND', (1,0), (1,0), c_accent_bg),
        ('BACKGROUND', (0,1), (0,1), c_accent_bg),
        ('BACKGROUND', (1,1), (1,1), c_light_bg),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('PADDING', (0,0), (-1,-1), 5),
        ('BOX', (0,0), (0,0), 0.5, c_border),
        ('BOX', (1,0), (1,0), 0.5, c_border),
        ('BOX', (0,1), (0,1), 0.5, c_border),
        ('BOX', (1,1), (1,1), 0.5, c_border),
    ]))
    story.append(prob_table)
    story.append(Spacer(1, 6))

    # ---------------- SECTION 2: FACTORY CAPACITIES & PRODUCTION SNAPSHOT ----------------
    story.append(Paragraph("2. AVL FACTORY CAPACITIES & MANUFACTURING SPECIFICATIONS", sec_heading))

    cap_headers = [Paragraph("Production Unit", table_header), Paragraph("Covered Area / Floors", table_header), Paragraph("Monthly / Daily Capacity", table_header), Paragraph("Core Specialties & Capabilities", table_header)]
    
    cap_rows = [
        [
            Paragraph("Knit Garments Unit", table_cell_bold),
            Paragraph("78,500 sq. ft. (5 Floors)", table_cell),
            Paragraph("<b>2.0+ Million Pcs</b> / Month", table_cell),
            Paragraph("High-volume knitwear, t-shirts, polo shirts, fleece & fashion knits.", table_cell)
        ],
        [
            Paragraph("Woven Garments Unit", table_cell_bold),
            Paragraph("114,800 sq. ft. (6 Floors)", table_cell),
            Paragraph("<b>1.5+ Million Pcs</b> / Month", table_cell),
            Paragraph("Casual & formal trousers, denim, woven shirts, jackets & outerwear.", table_cell)
        ],
        [
            Paragraph("Fabric Knitting Division", table_cell_bold),
            Paragraph("State-of-the-art Circular Knits", table_cell),
            Paragraph("<b>10,000 kg</b> / Day", table_cell),
            Paragraph("Single jersey, rib, interlock, pique, terry, and custom elastane blends.", table_cell)
        ],
        [
            Paragraph("Yarn Dyeing & Finishing", table_cell_bold),
            Paragraph("Bruckner Stenters & Lafer Compactors", table_cell),
            Paragraph("<b>15,000 kg</b> / Day", table_cell),
            Paragraph("Eco-friendly open-width & tubular fabric dyeing with zero chemical discharge.", table_cell)
        ],
        [
            Paragraph("Facility Footprint & Green Ratio", table_cell_bold),
            Paragraph("3.67 Acres Total Land", table_cell),
            Paragraph("<b>42.9% Open Green Area</b>", table_cell),
            Paragraph("154,251 sq. ft. total covered space; 3,965+ skilled workforce.", table_cell)
        ]
    ]

    cap_table = Table([cap_headers] + cap_rows, colWidths=[105, 110, 115, 210])
    cap_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_primary),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
        ('GRID', (0,0), (-1,-1), 0.5, c_border),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, c_light_bg]),
    ]))
    story.append(cap_table)
    story.append(Spacer(1, 6))

    # ---------------- SECTION 3: GLOBAL COMPLIANCE & MATERIALS ----------------
    story.append(Paragraph("3. CERTIFICATIONS, COMPLIANCE & SUSTAINABILITY CREDENTIALS", sec_heading))

    cert_data = [
        [
            Paragraph("<b>Social & Ethical Compliance:</b>", table_cell_bold),
            Paragraph("<b>BSCI</b> (Business Social Compliance Initiative) & <b>SEDEX</b> audited facility ensuring ethical labor & worker safety.", table_cell)
        ],
        [
            Paragraph("<b>Organic & Material Standards:</b>", table_cell_bold),
            Paragraph("<b>GOTS</b> (Global Organic Textile Standard) & <b>OCS</b> (Organic Content Standard) certified organic cotton supply chain.", table_cell)
        ],
        [
            Paragraph("<b>Recycled Textile Content:</b>", table_cell_bold),
            Paragraph("<b>GRS</b> (Global Recycled Standard) & <b>RCS</b> (Recycled Claim Standard) for sustainable recycled polyester & denim.", table_cell)
        ],
        [
            Paragraph("<b>Product Safety & Eco-Impact:</b>", table_cell_bold),
            Paragraph("<b>OEKO-TEX® Standard 100</b>, <b>ZDHC</b> (Zero Discharge of Hazardous Chemicals), and <b>Higg Index</b> aligned operations.", table_cell)
        ]
    ]

    cert_table = Table(cert_data, colWidths=[140, 400])
    cert_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,-1), c_light_bg),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
        ('GRID', (0,0), (-1,-1), 0.5, c_border),
    ]))
    story.append(cert_table)
    story.append(Spacer(1, 6))

    # ---------------- SECTION 4: SYSTEM ARCHITECTURE & BUYER ADVANTAGE ----------------
    story.append(Paragraph("4. TECHNOLOGY ARCHITECTURE & WHY PARTNER WITH AVL", sec_heading))

    tech_box_content = [
        [
            Paragraph("<b>AI System Architecture:</b> Built on Django REST Framework, OpenAI <b>text-embedding-3-small</b>, and <b>gpt-4o-mini</b> with real-time SSE streaming. Integrates live crawling of official AVL specifications so prospective buyers receive instant, verifiable technical answers on fabric blends (100% Cotton, BCI, CVC, Viscose, Linen, Ripstop), lead times, and shipping logistics.<br/><br/>"
                      "<b>Why AVL is the Preferred Manufacturing Partner:</b> Combining 20+ years of export excellence (founded 2002), 3.5M+ monthly garment capacity, 100% verified compliance, and an industry-leading AI communication infrastructure to give global retailers a seamless, fast, and transparent sourcing experience.", body_style)
        ]
    ]

    tech_table = Table(tech_box_content, colWidths=[540])
    tech_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,0), c_accent_bg),
        ('BOX', (0,0), (0,0), 1, c_teal),
        ('PADDING', (0,0), (0,0), 6),
        ('VALIGN', (0,0), (0,0), 'MIDDLE')
    ]))
    story.append(tech_table)
    story.append(Spacer(1, 6))

    # ---------------- CALL TO ACTION CARD ----------------
    cta_content = [
        [
            Paragraph("<b>READY TO PLACE YOUR ORDERS WITH AVL GROUP?</b>", ParagraphStyle('CTATitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, leading=10, textColor=colors.white)),
            Paragraph("<b>Direct Sourcing Contact:</b> avl@faiyaz-group.com | <b>Location:</b> Savar, Dhaka, Bangladesh (17km from DAC Airport)", ParagraphStyle('CTAText', parent=styles['Normal'], fontName='Helvetica', fontSize=7.5, leading=9, alignment=2, textColor=colors.white))
        ]
    ]
    cta_table = Table(cta_content, colWidths=[230, 310])
    cta_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), c_primary),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('PADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(cta_table)

    # Build PDF
    canvas_maker = SinglePageCanvas
    doc.build(story, canvasmaker=canvas_maker)
    print(f"Successfully generated {filename}")

if __name__ == "__main__":
    build_pdf()
