"""
Regenerate all SmartServe architectural diagrams with large, readable fonts.
Saves PNGs to docs/assets/ overwriting existing files.
"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import matplotlib.patheffects as pe

os.makedirs("docs/assets", exist_ok=True)

PDEU_BLUE = "#003366"
FOREST_GREEN = "#1A3026"
LIGHT_BLUE = "#E8F0F8"
LIGHT_GREEN = "#E8F4ED"
LIGHT_GRAY = "#F5F5F5"
MID_GRAY = "#CCCCCC"
DARK = "#222222"
WHITE = "#FFFFFF"
ORANGE = "#E65C00"
TEAL = "#005F6B"

# ============================================================
# 1. SYSTEM ARCHITECTURE DIAGRAM
# ============================================================
def draw_architecture():
    fig, ax = plt.subplots(figsize=(18, 12))
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 12)
    ax.axis('off')
    fig.patch.set_facecolor(WHITE)

    ax.set_title("SmartServe — System Architecture (Final State)", fontsize=22, fontweight='bold',
                 color=PDEU_BLUE, pad=18)

    def box(x, y, w, h, label, sublabel="", bg=LIGHT_BLUE, border=PDEU_BLUE, fontsize=13):
        rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08",
                              linewidth=2, edgecolor=border, facecolor=bg)
        ax.add_patch(rect)
        if sublabel:
            ax.text(x + w/2, y + h/2 + 0.18, label, ha='center', va='center',
                    fontsize=fontsize, fontweight='bold', color=PDEU_BLUE, wrap=True)
            ax.text(x + w/2, y + h/2 - 0.22, sublabel, ha='center', va='center',
                    fontsize=fontsize - 2, color=DARK)
        else:
            ax.text(x + w/2, y + h/2, label, ha='center', va='center',
                    fontsize=fontsize, fontweight='bold', color=PDEU_BLUE, wrap=True)

    def band(x, y, w, h, label, bg, fontsize=15):
        rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05",
                              linewidth=2, edgecolor=DARK, facecolor=bg, alpha=0.3)
        ax.add_patch(rect)
        ax.text(x + 0.2, y + h - 0.3, label, ha='left', va='top',
                fontsize=fontsize, fontweight='bold', color=DARK)

    def arrow(x1, y1, x2, y2, label="", color=PDEU_BLUE):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=2))
        if label:
            mx, my = (x1+x2)/2, (y1+y2)/2
            ax.text(mx+0.1, my, label, fontsize=10, color=color)

    # Tier bands
    band(0.3, 8.8, 17.4, 2.8, "TIER 1: PRESENTATION LAYER  (React 18 + Vite SPAs)", LIGHT_BLUE)
    band(0.3, 6.0, 17.4, 2.5, "TIER 2: API GATEWAY  (FastAPI / Uvicorn, Port 8000)", LIGHT_GREEN)
    band(0.3, 3.5, 8.4, 2.2, "TIER 3: DOMAIN MODULES  (FastAPI Routers)", LIGHT_BLUE)
    band(9.0, 3.5, 8.7, 2.2, "TIER 3: ASYNC EVENT BUS  (Apache Kafka 3.8, Port 9092)", "#FFF8E1")
    band(0.3, 0.6, 17.4, 2.6, "TIER 4: PERSISTENCE  (PostgreSQL 16 / SQLite + In-Memory Cache)", "#F3E5F5")

    # Frontend boxes
    box(0.6, 9.2, 3.5, 1.9, "Customer Portal", "Port 5174  |  React+Vite+Tailwind", bg=LIGHT_BLUE)
    box(4.5, 9.2, 3.5, 1.9, "Provider Portal", "Port 5175  |  React+Vite+Leaflet", bg=LIGHT_BLUE)
    box(8.4, 9.2, 3.5, 1.9, "Admin Console", "Port 5173  |  React+Recharts", bg=LIGHT_BLUE)
    box(12.3, 9.2, 3.5, 1.9, "Landing Gateway", "Port 5176  |  React+Tailwind", bg=LIGHT_BLUE)
    box(16.1, 9.2, 1.4, 1.9, "Mobile\n(PWA)", bg=LIGHT_BLUE, fontsize=11)

    # API Layer
    box(0.6, 6.4, 7.5, 1.6, "FastAPI REST Engine", "JWT RBAC Auth  |  Pydantic V2  |  Async Routes", bg=LIGHT_GREEN, border=FOREST_GREEN)
    box(8.5, 6.4, 5.0, 1.6, "WebSocket Server", "/ws/stream  |  Real-Time Telemetry", bg=LIGHT_GREEN, border=FOREST_GREEN)
    box(13.9, 6.4, 3.8, 1.6, "OCR Service\n(PaddleOCR + EasyOCR)", bg="#FFF3E0", border=ORANGE, fontsize=11)

    # Domain modules
    box(0.5, 3.8, 2.0, 1.6, "Catalog\n/services", bg=LIGHT_BLUE, fontsize=11)
    box(2.7, 3.8, 2.0, 1.6, "Bookings\n/customer", bg=LIGHT_BLUE, fontsize=11)
    box(4.9, 3.8, 2.0, 1.6, "Providers\n/providers", bg=LIGHT_BLUE, fontsize=11)
    box(7.1, 3.8, 1.5, 1.6, "Admin\n/admin", bg=LIGHT_BLUE, fontsize=11)

    # Kafka
    box(9.2, 3.8, 3.5, 1.6, "Kafka Topics\nbooking.events\ngps.stream", bg="#FFF8E1", border=ORANGE, fontsize=11)
    box(13.0, 3.8, 3.0, 1.6, "Kafka Consumers\nNotification\nAudit Log", bg="#FFF8E1", border=ORANGE, fontsize=11)
    box(16.2, 3.8, 1.3, 1.6, "Redis\n(Cache)", bg=LIGHT_BLUE, fontsize=10)

    # Persistence
    box(0.5, 0.9, 4.5, 1.8, "PostgreSQL 16\n(Production / Staging)", bg="#F3E5F5", border=TEAL)
    box(5.2, 0.9, 4.0, 1.8, "SQLite (Dev)\nsmartserve_dev.db", bg="#F3E5F5", border=TEAL)
    box(9.4, 0.9, 4.0, 1.8, "SQLAlchemy 2.0 ORM\nConnection Pool (pre-ping)", bg="#F3E5F5", border=TEAL)
    box(13.6, 0.9, 4.0, 1.8, "Docker Compose\n5 Isolated Services", bg="#F3E5F5", border=TEAL)

    # Arrows (frontend → API)
    for x in [2.35, 6.25, 10.15, 14.05]:
        arrow(x, 9.2, x, 8.0, color=PDEU_BLUE)
    # API → Modules
    for x in [1.5, 3.7, 5.9, 7.85]:
        arrow(x, 6.4, x, 5.4, color=FOREST_GREEN)
    # API → Kafka
    arrow(8.1, 7.0, 9.2, 5.4, "events", color=ORANGE)
    # Modules → DB
    arrow(4.5, 3.8, 4.5, 2.7, color=TEAL)
    arrow(10.5, 3.8, 10.5, 2.7, color=TEAL)

    plt.tight_layout()
    plt.savefig("docs/assets/architecture_diagram.png", dpi=150, bbox_inches='tight',
                facecolor=WHITE, edgecolor='none')
    plt.close()
    print("  ✓ architecture_diagram.png")


# ============================================================
# 2. DFD LEVEL 0 — CONTEXT DIAGRAM
# ============================================================
def draw_dfd_level_0():
    fig, ax = plt.subplots(figsize=(16, 10))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 10)
    ax.axis('off')
    fig.patch.set_facecolor(WHITE)
    ax.set_title("Data Flow Diagram — Level 0: Context Boundary", fontsize=20, fontweight='bold',
                 color=PDEU_BLUE, pad=14)

    def ext_entity(x, y, label, color=PDEU_BLUE):
        rect = plt.Rectangle((x-1.1, y-0.5), 2.2, 1.0, linewidth=2, edgecolor=color, facecolor=LIGHT_BLUE)
        ax.add_patch(rect)
        ax.text(x, y, label, ha='center', va='center', fontsize=13, fontweight='bold', color=color)

    def center_circle():
        circ = plt.Circle((8, 5), 2.2, linewidth=3, edgecolor=FOREST_GREEN, facecolor=LIGHT_GREEN)
        ax.add_patch(circ)
        ax.text(8, 5.3, "SmartServe", ha='center', va='center', fontsize=16, fontweight='bold', color=FOREST_GREEN)
        ax.text(8, 4.7, "Platform Core", ha='center', va='center', fontsize=13, color=FOREST_GREEN)

    def arr(x1, y1, x2, y2, label="", color=DARK, offset=(0,0.15)):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=2))
        if label:
            mx = (x1+x2)/2 + offset[0]
            my = (y1+y2)/2 + offset[1]
            ax.text(mx, my, label, ha='center', va='bottom', fontsize=10, color=color,
                    bbox=dict(boxstyle='round,pad=0.1', facecolor=WHITE, edgecolor='none', alpha=0.8))

    center_circle()

    # External entities
    ext_entity(2, 8.5, "Customer", PDEU_BLUE)
    ext_entity(14, 8.5, "Provider / Technician", FOREST_GREEN)
    ext_entity(2, 1.5, "Administrator", "#8B0000")
    ext_entity(14, 1.5, "Partner Brand\n(Swiggy/Zomato)", ORANGE)
    ext_entity(8, 9.5, "Govt. ID Repository\n(Aadhaar / PAN)", TEAL)

    # Arrows Customer ↔ Core
    arr(3.1, 8.5, 5.9, 6.5, "Browse, Book, Pay", color=PDEU_BLUE, offset=(0.5, 0.15))
    arr(5.9, 6.0, 3.1, 8.0, "Booking Status, OTP, GPS, Warranty", color=PDEU_BLUE, offset=(-0.8, -0.2))

    # Arrows Provider ↔ Core
    arr(12.9, 8.5, 10.1, 6.5, "Job Accept, GPS, OTP, Photos", color=FOREST_GREEN, offset=(-0.5, 0.15))
    arr(10.1, 6.0, 12.9, 8.0, "Dispatch, Schedule, COD Report", color=FOREST_GREEN, offset=(0.8, -0.2))

    # Arrows Admin ↔ Core
    arr(3.1, 1.5, 5.9, 3.5, "KYC Approve, Override FSM, Reports", color="#8B0000", offset=(0.5, -0.15))
    arr(5.9, 4.0, 3.1, 2.0, "Provider Docs, Revenue Data", color="#8B0000", offset=(-0.8, 0.2))

    # Partner Brand
    arr(10.1, 3.5, 12.9, 1.5, "Coupon Vouchers", color=ORANGE, offset=(0.5, -0.15))
    arr(12.9, 2.0, 10.1, 4.0, "Reward Trigger", color=ORANGE, offset=(-0.8, 0.2))

    # Govt ID
    arr(8, 9.0, 8, 7.2, "OCR Document Data", color=TEAL, offset=(0.6, 0.0))
    arr(7.6, 7.2, 7.6, 9.0, "Verification Status", color=TEAL, offset=(-0.8, 0.0))

    plt.tight_layout()
    plt.savefig("docs/assets/dfd_level_0.png", dpi=150, bbox_inches='tight',
                facecolor=WHITE, edgecolor='none')
    plt.close()
    print("  ✓ dfd_level_0.png")


# ============================================================
# 3. DFD LEVEL 1 — SUBSYSTEM DECOMPOSITION
# ============================================================
def draw_dfd_level_1():
    fig, ax = plt.subplots(figsize=(20, 14))
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 14)
    ax.axis('off')
    fig.patch.set_facecolor(WHITE)
    ax.set_title("Data Flow Diagram — Level 1: Subsystem Decomposition", fontsize=20, fontweight='bold',
                 color=PDEU_BLUE, pad=14)

    processes = [
        (3.5, 11.5, "1.0\nIdentity &\nAuthentication", LIGHT_BLUE, PDEU_BLUE),
        (10, 11.5, "2.0\nKYC & OCR\nDocument Engine", LIGHT_BLUE, PDEU_BLUE),
        (16.5, 11.5, "3.0\nCatalog\nDiscovery", LIGHT_BLUE, PDEU_BLUE),
        (3.5, 7.0, "4.0\nBooking &\nState Machine", LIGHT_GREEN, FOREST_GREEN),
        (10, 7.0, "5.0\nLive Telemetry\n& GPS Tracking", LIGHT_GREEN, FOREST_GREEN),
        (16.5, 7.0, "6.0\nTwo-Stage OTP\nVerification", LIGHT_GREEN, FOREST_GREEN),
        (3.5, 2.5, "7.0\nPayment &\nCOD Audit", "#FFF3E0", ORANGE),
        (10, 2.5, "8.0\nPost-Service\nWarranty", "#FFF3E0", ORANGE),
        (16.5, 2.5, "9.0\nGamification\n& Rewards", "#FFF3E0", ORANGE),
    ]
    for (x, y, label, bg, border) in processes:
        circ = plt.Circle((x, y), 1.3, linewidth=2.5, edgecolor=border, facecolor=bg)
        ax.add_patch(circ)
        ax.text(x, y, label, ha='center', va='center', fontsize=11.5, fontweight='bold',
                color=border, multialignment='center')

    # Data stores (rectangles, open sides)
    stores = [
        (0.3, 10.8, "DS1: Users/Auth DB"),
        (0.3, 6.3, "DS2: Bookings DB"),
        (0.3, 1.8, "DS3: Payments DB"),
        (17.5, 6.3, "DS4: OTP Store"),
        (17.5, 1.8, "DS5: Vouchers DB"),
    ]
    for (x, y, label) in stores:
        ax.plot([x, x+2.6], [y+0.5, y+0.5], color=DARK, lw=2)
        ax.plot([x, x+2.6], [y, y], color=DARK, lw=2)
        ax.plot([x, x], [y, y+0.5], color=DARK, lw=2)
        ax.text(x+1.3, y+0.25, label, ha='center', va='center', fontsize=10, color=DARK)

    def arr(x1, y1, x2, y2, label="", color=DARK):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=2))
        if label:
            mx, my = (x1+x2)/2, (y1+y2)/2
            ax.text(mx+0.1, my+0.1, label, ha='center', va='bottom', fontsize=9.5, color=color,
                    bbox=dict(boxstyle='round,pad=0.08', facecolor=WHITE, edgecolor='none', alpha=0.9))

    # Flows
    arr(3.5, 10.2, 3.5, 8.3, "Authenticated Session", PDEU_BLUE)
    arr(2.2, 11.5, 0.9, 10.9, "Store Token", PDEU_BLUE)
    arr(10, 10.2, 10, 8.3, "Verified KYC Status", PDEU_BLUE)
    arr(16.5, 10.2, 16.5, 8.3, "Service List", PDEU_BLUE)
    arr(3.5, 5.7, 3.5, 3.8, "Payment Trigger", ORANGE)
    arr(0.9, 6.3, 2.2, 7.0, "Read Bookings", FOREST_GREEN)
    arr(4.8, 7.0, 8.7, 7.0, "Booking Created", FOREST_GREEN)
    arr(11.3, 7.0, 15.2, 7.0, "ARRIVED → OTP Gen", FOREST_GREEN)
    arr(16.5, 5.7, 16.5, 3.8, "OTP Verified", FOREST_GREEN)
    arr(16.5, 1.2, 16.5, 0.5, "Write Voucher", ORANGE)
    arr(10, 5.7, 10, 3.8, "Completed Signal", ORANGE)
    arr(10, 1.2, 10, 0.4, "Warranty Record", ORANGE)
    arr(4.8, 2.5, 8.7, 2.5, "COD Reconciled", ORANGE)

    ax.text(10, 13.5, "External Actors: Customer | Provider | Administrator | Govt. ID Repository | Partner Brands",
            ha='center', va='center', fontsize=12, color=DARK, style='italic')

    plt.tight_layout()
    plt.savefig("docs/assets/dfd_level_1.png", dpi=150, bbox_inches='tight',
                facecolor=WHITE, edgecolor='none')
    plt.close()
    print("  ✓ dfd_level_1.png")


# ============================================================
# 4. UML CLASS DIAGRAM
# ============================================================
def draw_class_diagram():
    fig, ax = plt.subplots(figsize=(22, 15))
    ax.set_xlim(0, 22)
    ax.set_ylim(0, 15)
    ax.axis('off')
    fig.patch.set_facecolor(WHITE)
    ax.set_title("SmartServe — UML Domain Entity Class Diagram", fontsize=20, fontweight='bold',
                 color=PDEU_BLUE, pad=14)

    def uml_class(ax, x, y, w, class_name, attributes, methods, hdr_bg=PDEU_BLUE, fontsize=11.5):
        h_hdr = 0.65
        row_h = 0.42
        sep = 0.08
        attr_h = len(attributes) * row_h + sep
        meth_h = len(methods) * row_h + sep
        total_h = h_hdr + attr_h + meth_h
        # Header
        hdr = FancyBboxPatch((x, y - h_hdr), w, h_hdr, boxstyle="square,pad=0",
                             linewidth=2, edgecolor=DARK, facecolor=hdr_bg)
        ax.add_patch(hdr)
        ax.text(x + w/2, y - h_hdr/2, class_name, ha='center', va='center',
                fontsize=fontsize+1, fontweight='bold', color=WHITE)
        # Attributes section
        attr_rect = FancyBboxPatch((x, y - h_hdr - attr_h), w, attr_h, boxstyle="square,pad=0",
                                   linewidth=1.5, edgecolor=MID_GRAY, facecolor=LIGHT_BLUE)
        ax.add_patch(attr_rect)
        for i, attr in enumerate(attributes):
            ay = y - h_hdr - (i+0.7)*row_h
            ax.text(x + 0.12, ay, attr, ha='left', va='center', fontsize=fontsize-1, color=DARK,
                    fontfamily='monospace')
        # Methods section
        meth_rect = FancyBboxPatch((x, y - h_hdr - attr_h - meth_h), w, meth_h, boxstyle="square,pad=0",
                                   linewidth=1.5, edgecolor=MID_GRAY, facecolor=LIGHT_GREEN)
        ax.add_patch(meth_rect)
        for i, meth in enumerate(methods):
            my = y - h_hdr - attr_h - (i+0.7)*row_h
            ax.text(x + 0.12, my, meth, ha='left', va='center', fontsize=fontsize-1,
                    color=FOREST_GREEN, fontfamily='monospace', style='italic')
        return total_h

    def assoc(x1, y1, x2, y2, label="", style="-|>", color=DARK):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle=style, color=color, lw=2))
        if label:
            mx, my = (x1+x2)/2, (y1+y2)/2
            ax.text(mx+0.08, my+0.1, label, fontsize=10, color=color, fontweight='bold')

    # --- User ---
    uml_class(ax, 0.3, 14.5, 4.5, "User",
              ["+ id: UUID (PK)", "+ email: String", "+ password_hash: String",
               "+ role: UserRole (enum)", "+ is_active: Boolean", "+ created_at: DateTime"],
              ["+ verify_password(pw): bool", "+ generate_jwt_token(): str"])

    # --- Customer ---
    uml_class(ax, 0.3, 9.5, 4.5, "Customer",
              ["+ id: UUID (PK)", "+ user_id: UUID (FK → User)", "+ full_name: String",
               "+ phone_number: String", "+ address_line1: String", "+ city, pincode: String"],
              ["+ get_active_bookings(): list", "+ create_booking(svc_id): Booking",
               "+ cancel_booking(b_id): void"])

    # --- Provider ---
    uml_class(ax, 5.5, 14.5, 5.0, "Provider",
              ["+ id: UUID (PK)", "+ user_id: UUID (FK → User)", "+ business_name: String",
               "+ rating: Float (avg)", "+ is_verified: Boolean", "+ kyc_status: KYCStatus (enum)"],
              ["+ update_availability(slots): void", "+ accept_booking(b_id): void",
               "+ complete_with_otp(otp): bool"])

    # --- Booking ---
    uml_class(ax, 5.5, 9.5, 5.5, "Booking",
              ["+ id: UUID (PK)", "+ customer_id: UUID (FK → Customer)",
               "+ provider_id: UUID (FK → Provider)", "+ service_id: UUID (FK → Service)",
               "+ status: BookingStatus (enum)", "+ scheduled_time: DateTime",
               "+ total_amount: Decimal", "+ start_otp: String", "+ completion_otp: String"],
              ["+ transition_to(new_state): bool", "+ verify_completion_otp(otp): bool",
               "+ append_audit_trail(): void"])

    # --- Service ---
    uml_class(ax, 11.5, 14.5, 5.0, "Service",
              ["+ id: UUID (PK)", "+ category_id: UUID (FK → Category)",
               "+ title: String", "+ base_price: Decimal",
               "+ duration_minutes: Integer", "+ is_active: Boolean"],
              ["+ calculate_final_price(): Decimal", "+ get_inclusions(): list"])

    # --- Category ---
    uml_class(ax, 17.0, 14.5, 4.6, "Category",
              ["+ id: UUID (PK)", "+ name: String (unique)", "+ description: String",
               "+ icon_url: String", "+ sort_order: Integer"],
              ["+ get_active_services(): list", "+ get_subcategory_count(): int"])

    # --- DocumentVerification ---
    uml_class(ax, 11.5, 9.0, 5.5, "DocumentVerification",
              ["+ id: UUID (PK)", "+ provider_id: UUID (FK → Provider)",
               "+ document_type: DocType (enum)", "+ file_url: String",
               "+ ocr_extracted_text: Text", "+ confidence_score: Float",
               "+ status: VerificationStatus (enum)"],
              ["+ process_dual_ocr(): dict", "+ calculate_risk_score(): float"])

    # --- WarrantyClaim ---
    uml_class(ax, 17.0, 9.0, 4.6, "WarrantyClaim",
              ["+ id: UUID (PK)", "+ booking_id: UUID (FK → Booking)",
               "+ issue_description: Text", "+ filed_at: DateTime",
               "+ resolved_at: DateTime", "+ status: ClaimStatus"],
              ["+ file_claim(): void", "+ resolve_rework(): void"])

    # --- CombinedBooking ---
    uml_class(ax, 0.3, 4.2, 5.5, "CombinedBooking",
              ["+ id: UUID (PK)", "+ customer_id: UUID (FK → Customer)",
               "+ total_amount: Decimal", "+ bundle_discount: Decimal",
               "+ coupon_code: String", "+ coupon_discount: Decimal",
               "+ status: CombinedStatus (enum)"],
              ["+ apply_bundle_discount(): Decimal", "+ get_individual_bookings(): list"])

    # Associations
    assoc(2.55, 11.4, 2.55, 9.5, "1:1", style="-|>")       # User → Customer
    assoc(5.5, 13.4, 5.3, 12.1, "1:1", style="-|>")         # User → Provider (diagonal)
    assoc(5.5, 7.5, 5.5, 5.8, "1:N", style="-|>")           # Customer → Booking (through combined)
    assoc(8.3, 9.5, 8.3, 8.4, "1:N", style="-|>")           # Provider → Booking
    assoc(11.5, 12.6, 10.6, 12.1, "1:N", style="-|>")       # Service → Booking
    assoc(13.9, 14.5, 13.9, 13.4, "N:1", style="-|>")       # Service → Category
    assoc(10.5, 8.5, 11.5, 8.0, "1:N", style="-|>")         # Provider → DocVerification
    assoc(9.6, 8.0, 17.0, 8.3, "1:N", style="-|>")          # Booking → WarrantyClaim
    assoc(5.5, 2.3, 4.5, 2.3, "1:N", style="-|>", color=ORANGE)  # Customer → CombinedBooking

    plt.tight_layout()
    plt.savefig("docs/assets/class_diagram.png", dpi=150, bbox_inches='tight',
                facecolor=WHITE, edgecolor='none')
    plt.close()
    print("  ✓ class_diagram.png")


# ============================================================
# 5. FSM STATE DIAGRAM
# ============================================================
def draw_fsm():
    fig, ax = plt.subplots(figsize=(18, 12))
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 12)
    ax.axis('off')
    fig.patch.set_facecolor(WHITE)
    ax.set_title("SmartServe — Booking Finite State Machine (FSM)", fontsize=20, fontweight='bold',
                 color=PDEU_BLUE, pad=14)

    states = {
        "REQUESTED":    (2.0, 9.5),
        "ASSIGNED":     (6.5, 9.5),
        "ACCEPTED":     (11.0, 9.5),
        "ON_THE_WAY":   (15.5, 9.5),
        "ARRIVED":      (15.5, 6.0),
        "STARTED":      (11.0, 6.0),
        "COMPLETED":    (6.5, 6.0),
        "CANCELLED":    (2.0, 3.0),
    }
    colors = {
        "REQUESTED": ("#E3F2FD", PDEU_BLUE),
        "ASSIGNED":  ("#E8EAF6", PDEU_BLUE),
        "ACCEPTED":  ("#E8F5E9", FOREST_GREEN),
        "ON_THE_WAY": ("#F3E5F5", "#6A1B9A"),
        "ARRIVED":   ("#FFF8E1", ORANGE),
        "STARTED":   ("#FFF3E0", ORANGE),
        "COMPLETED": ("#E8F5E9", FOREST_GREEN),
        "CANCELLED": ("#FFEBEE", "#C62828"),
    }

    for name, (x, y) in states.items():
        bg, border = colors[name]
        rect = FancyBboxPatch((x-1.6, y-0.55), 3.2, 1.1, boxstyle="round,pad=0.1",
                              linewidth=2.5, edgecolor=border, facecolor=bg)
        ax.add_patch(rect)
        ax.text(x, y, name, ha='center', va='center', fontsize=13, fontweight='bold', color=border)

    # Initial dot
    circ0 = plt.Circle((2.0, 11.2), 0.2, color=DARK)
    ax.add_patch(circ0)

    def tr(s1, s2, label, offset=(0, 0.25), color=DARK):
        x1, y1 = states[s1]
        x2, y2 = states[s2]
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=2.5,
                                   connectionstyle="arc3,rad=0.0"))
        mx = (x1+x2)/2 + offset[0]
        my = (y1+y2)/2 + offset[1]
        ax.text(mx, my, label, ha='center', va='bottom', fontsize=10, color=color, style='italic',
                bbox=dict(boxstyle='round,pad=0.1', facecolor=WHITE, edgecolor='none', alpha=0.9))

    # Initial arrow
    ax.annotate("", xy=(2.0, 10.05), xytext=(2.0, 11.0),
                arrowprops=dict(arrowstyle="-|>", color=DARK, lw=2))

    # Transitions (happy path)
    tr("REQUESTED",  "ASSIGNED",   "Dispatcher assigns",  (0, 0.3), PDEU_BLUE)
    tr("ASSIGNED",   "ACCEPTED",   "Provider accepts",    (0, 0.3), PDEU_BLUE)
    tr("ACCEPTED",   "ON_THE_WAY", "Provider departs",    (0, 0.3), FOREST_GREEN)
    tr("ON_THE_WAY", "ARRIVED",    "Geofence: 150m",      (0.4, 0), FOREST_GREEN)
    tr("ARRIVED",    "STARTED",    "Start OTP ✓",         (0, 0.3), ORANGE)
    tr("STARTED",    "COMPLETED",  "Completion OTP ✓\n+ Warranty active", (0, 0.3), FOREST_GREEN)

    # Cancellation arrows (curved)
    ax.annotate("", xy=(2.0, 3.55), xytext=(2.0, 8.95),
                arrowprops=dict(arrowstyle="-|>", color="#C62828", lw=2.5,
                                connectionstyle="arc3,rad=-0.4"))
    ax.text(0.3, 6.3, "Customer / Admin\ncancel", ha='center', va='center', fontsize=10,
            color="#C62828", style='italic')

    ax.annotate("", xy=(2.0, 3.55), xytext=(6.5, 8.95),
                arrowprops=dict(arrowstyle="-|>", color="#C62828", lw=2,
                                connectionstyle="arc3,rad=-0.3"))

    # Legend
    legend_items = [
        (mpatches.Patch(facecolor=LIGHT_BLUE, edgecolor=PDEU_BLUE, linewidth=2), "Initial States"),
        (mpatches.Patch(facecolor=LIGHT_GREEN, edgecolor=FOREST_GREEN, linewidth=2), "In-Progress / Completed"),
        (mpatches.Patch(facecolor="#FFF3E0", edgecolor=ORANGE, linewidth=2), "OTP Verification Required"),
        (mpatches.Patch(facecolor="#FFEBEE", edgecolor="#C62828", linewidth=2), "Cancelled (Terminal)"),
    ]
    ax.legend([x[0] for x in legend_items], [x[1] for x in legend_items],
              loc='lower right', fontsize=11, framealpha=0.9)

    # Notes
    ax.text(9, 1.5,
            "Guard: Provider must be KYC-verified & slot unoccupied  |  Start OTP = 4-digit, customer-generated  |  Completion OTP activates 7-day warranty",
            ha='center', va='center', fontsize=11, color=DARK, style='italic')

    plt.tight_layout()
    plt.savefig("docs/assets/fsm_state_diagram.png", dpi=150, bbox_inches='tight',
                facecolor=WHITE, edgecolor='none')
    plt.close()
    print("  ✓ fsm_state_diagram.png")


# ============================================================
# 6. SEQUENCE SWIMLANE DIAGRAM
# ============================================================
def draw_sequence():
    fig, ax = plt.subplots(figsize=(20, 14))
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 14)
    ax.axis('off')
    fig.patch.set_facecolor(WHITE)
    ax.set_title("UML Swimlane Sequence — End-to-End Booking Lifecycle", fontsize=20, fontweight='bold',
                 color=PDEU_BLUE, pad=14)

    lanes = [
        (2.5, "Customer\nPortal", PDEU_BLUE),
        (7.0, "FastAPI\nBackend", FOREST_GREEN),
        (12.0, "Provider\nPortal", ORANGE),
        (17.0, "Admin\nConsole", "#6A1B9A"),
    ]
    lane_xs = [l[0] for l in lanes]

    for x, name, color in lanes:
        rect = FancyBboxPatch((x-1.5, 12.8), 3.0, 0.9, boxstyle="round,pad=0.08",
                              linewidth=2, edgecolor=color, facecolor=color)
        ax.add_patch(rect)
        ax.text(x, 13.25, name, ha='center', va='center', fontsize=14, fontweight='bold', color=WHITE,
                multialignment='center')
        ax.plot([x, x], [12.8, 0.3], color=color, lw=1.5, linestyle='--', alpha=0.5)

    # Steps
    steps = [
        (12.5, 2.5, 7.0, "Browse catalog & select services", PDEU_BLUE),
        (12.0, 7.0, 2.5, "Return: service list (14 sectors, 457 services)", FOREST_GREEN),
        (11.5, 2.5, 7.0, "POST /bookings/combined (bundle cart)", PDEU_BLUE),
        (11.0, 7.0, 17.0, "Notify Admin: booking REQUESTED", FOREST_GREEN),
        (10.5, 17.0, 7.0, "Admin assigns Provider → ASSIGNED", "#6A1B9A"),
        (10.0, 7.0, 12.0, "PUSH: Job dispatch to Provider", FOREST_GREEN),
        (9.5, 12.0, 7.0, "Provider accepts → ACCEPTED", ORANGE),
        (9.0, 7.0, 2.5, "WebSocket: 'Provider en route'", FOREST_GREEN),
        (8.5, 12.0, 7.0, "POST /location: GPS coords streaming", ORANGE),
        (8.0, 7.0, 2.5, "WebSocket: Live map polyline update", FOREST_GREEN),
        (7.5, 7.0, 2.5, "FSM: ARRIVED — display Start OTP to customer", FOREST_GREEN),
        (7.0, 12.0, 7.0, "POST /verify-otp (Start OTP from customer)", ORANGE),
        (6.5, 7.0, 12.0, "OTP valid → state: STARTED, unlock photos", FOREST_GREEN),
        (6.0, 12.0, 7.0, "Upload Before/After Photos", ORANGE),
        (5.5, 12.0, 7.0, "POST /verify-completion-otp (customer gives code)", ORANGE),
        (5.0, 7.0, 2.5, "COMPLETED: 7-day warranty activated, Spin Wheel!", FOREST_GREEN),
        (4.5, 12.0, 7.0, "POST COD: Mark Cash Collected (₹amount)", ORANGE),
        (4.0, 7.0, 17.0, "COD report → Admin reconciliation audit", FOREST_GREEN),
        (3.5, 7.0, 2.5, "Notify: Voucher reward ready (Zomato/Swiggy)", FOREST_GREEN),
    ]

    for (y, x1, x2, label, color) in steps:
        dx = x2 - x1
        ax.annotate("", xy=(x2, y), xytext=(x1, y),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=2.0))
        mx = (x1+x2)/2
        ax.text(mx, y+0.18, label, ha='center', va='bottom', fontsize=9.5, color=color,
                bbox=dict(boxstyle='round,pad=0.08', facecolor=WHITE, edgecolor='none', alpha=0.9))

    ax.text(10, 0.15, "All state transitions are ACID-atomic through SQLAlchemy ORM. OTPs are single-use cryptographic tokens.",
            ha='center', va='center', fontsize=10.5, color=DARK, style='italic')

    plt.tight_layout()
    plt.savefig("docs/assets/sequence_swimlane.png", dpi=150, bbox_inches='tight',
                facecolor=WHITE, edgecolor='none')
    plt.close()
    print("  ✓ sequence_swimlane.png")


# ============================================================
# 7. SYSTEM FLOWCHART
# ============================================================
def draw_flowchart():
    fig, ax = plt.subplots(figsize=(14, 20))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 20)
    ax.axis('off')
    fig.patch.set_facecolor(WHITE)
    ax.set_title("SmartServe — System Operational Workflow", fontsize=20, fontweight='bold',
                 color=PDEU_BLUE, pad=14)

    def rbox(x, y, w, h, label, bg=LIGHT_BLUE, border=PDEU_BLUE, fontsize=12):
        rect = FancyBboxPatch((x-w/2, y-h/2), w, h, boxstyle="round,pad=0.1",
                              linewidth=2, edgecolor=border, facecolor=bg)
        ax.add_patch(rect)
        ax.text(x, y, label, ha='center', va='center', fontsize=fontsize,
                fontweight='bold', color=border, multialignment='center')

    def diamond(x, y, w, h, label, border=ORANGE, fontsize=11):
        pts = [(x, y+h/2), (x+w/2, y), (x, y-h/2), (x-w/2, y)]
        poly = plt.Polygon(pts, closed=True, linewidth=2, edgecolor=border, facecolor="#FFF8E1")
        ax.add_patch(poly)
        ax.text(x, y, label, ha='center', va='center', fontsize=fontsize, color=border,
                fontweight='bold', multialignment='center')

    def oval(x, y, w, h, label, bg=DARK, fontsize=12):
        from matplotlib.patches import Ellipse
        ell = Ellipse((x, y), w, h, linewidth=2, edgecolor=bg, facecolor=bg)
        ax.add_patch(ell)
        ax.text(x, y, label, ha='center', va='center', fontsize=fontsize,
                fontweight='bold', color=WHITE)

    def arr(x1, y1, x2, y2, label="", color=DARK):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=2))
        if label:
            ax.text((x1+x2)/2+0.1, (y1+y2)/2+0.1, label, ha='center', fontsize=10, color=color)

    oval(7, 19.3, 3.5, 0.7, "START")
    rbox(7, 18.0, 5, 0.8, "Customer visits SmartServe portal", LIGHT_BLUE, PDEU_BLUE)
    rbox(7, 16.8, 5.5, 0.8, "Browse 14-sector catalog — select services", LIGHT_BLUE, PDEU_BLUE)
    rbox(7, 15.6, 5.5, 0.8, "Single or Bundle Cart → Schedule slot", LIGHT_BLUE, PDEU_BLUE)
    rbox(7, 14.4, 5.5, 0.8, "POST booking → FSM: REQUESTED", LIGHT_GREEN, FOREST_GREEN)
    diamond(7, 13.0, 5, 1.2, "Admin / System\nassigns Provider?")
    rbox(7, 11.6, 5.5, 0.8, "Provider receives dispatch → ACCEPTED", LIGHT_GREEN, FOREST_GREEN)
    rbox(7, 10.4, 5.5, 0.8, "Provider departs → GPS streaming → ON_THE_WAY", LIGHT_GREEN, FOREST_GREEN)
    rbox(7, 9.2, 5.5, 0.8, "Geofence 150m → ARRIVED → Start OTP generated", "#FFF3E0", ORANGE)
    diamond(7, 7.8, 5, 1.2, "Start OTP\nverified?")
    rbox(7, 6.5, 5.5, 0.8, "Service STARTED → Before Photos uploaded", "#FFF3E0", ORANGE)
    rbox(7, 5.3, 5.5, 0.8, "Work done → Completion OTP generated", "#FFF3E0", ORANGE)
    diamond(7, 3.9, 5, 1.2, "Completion OTP\nverified?")
    rbox(7, 2.7, 5.5, 0.8, "COMPLETED → 7-Day Warranty active + Spin Wheel", LIGHT_GREEN, FOREST_GREEN)
    rbox(7, 1.5, 5.5, 0.8, "COD reported → Admin audit reconciliation", LIGHT_BLUE, PDEU_BLUE)
    oval(7, 0.4, 3.5, 0.7, "END")

    # Arrows
    arr(7, 18.95, 7, 18.4)
    arr(7, 17.6, 7, 17.2)
    arr(7, 16.4, 7, 16.0)
    arr(7, 15.2, 7, 14.8)
    arr(7, 14.0, 7, 13.6)
    arr(7, 12.4, 7, 12.0)   # YES from diamond
    ax.text(7.3, 12.7, "YES", fontsize=11, color=FOREST_GREEN, fontweight='bold')
    arr(7, 11.2, 7, 10.8)
    arr(7, 10.0, 7, 9.6)
    arr(7, 8.8, 7, 8.4)
    arr(7, 7.2, 7, 6.9)     # YES
    ax.text(7.3, 7.5, "YES", fontsize=11, color=FOREST_GREEN, fontweight='bold')
    arr(7, 6.1, 7, 5.7)
    arr(7, 4.9, 7, 4.5)
    arr(7, 3.3, 7, 3.0)     # YES
    ax.text(7.3, 3.6, "YES", fontsize=11, color=FOREST_GREEN, fontweight='bold')
    arr(7, 2.3, 7, 1.9)
    arr(7, 1.1, 7, 0.75)

    # NO loops
    ax.annotate("", xy=(10.5, 13.0), xytext=(9.5, 13.0),
                arrowprops=dict(arrowstyle="-|>", color="#C62828", lw=2))
    ax.text(10.6, 13.05, "NO →\nRetry assign", fontsize=10, color="#C62828")
    ax.annotate("", xy=(10.5, 7.8), xytext=(9.5, 7.8),
                arrowprops=dict(arrowstyle="-|>", color="#C62828", lw=2))
    ax.text(10.6, 7.85, "NO →\nProvider re-enters OTP", fontsize=10, color="#C62828")
    ax.annotate("", xy=(10.5, 3.9), xytext=(9.5, 3.9),
                arrowprops=dict(arrowstyle="-|>", color="#C62828", lw=2))
    ax.text(10.6, 3.95, "NO →\nCustomer re-checks work", fontsize=10, color="#C62828")

    plt.tight_layout()
    plt.savefig("docs/assets/system_flowchart.png", dpi=150, bbox_inches='tight',
                facecolor=WHITE, edgecolor='none')
    plt.close()
    print("  ✓ system_flowchart.png")


if __name__ == "__main__":
    print("Generating SmartServe diagrams (large-font, final-eval quality)...")
    draw_architecture()
    draw_dfd_level_0()
    draw_dfd_level_1()
    draw_class_diagram()
    draw_fsm()
    draw_sequence()
    draw_flowchart()
    print("\nAll diagrams generated successfully!")
