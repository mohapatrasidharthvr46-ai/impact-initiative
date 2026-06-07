import streamlit as st
import plotly.graph_objects as go
import os

# 1. INITIALIZE SYSTEM FRAMEWORK & CONSTANTS
st.set_page_config(page_title="Impact Initiative | Next-Gen Philanthropy", layout="wide", page_icon="🎓")

# Strict Unit Price Matrix for Checkout Calculations
PRICE_MATRIX = {
    "Pens": 10,
    "Pencils": 5,
    "Notebooks": 50,
    "Geometry Boxes": 80
}

# 2. EMBED NEXT-GEN 3D PARTICLE ENGINE & PREMIUM GLASSMORPHIC STYLING
st.markdown(
    """
    <script src="https://cloudflare.com"></script>
    <script src="https://jsdelivr.net"></script>
    
    <div id="vanta-canvas" style="position: fixed; top: 0; left: 0; width: 100vw; height: 100vh; z-index: -2;"></div>
    
    <script>
        VANTA.DOTS({
            el: "#vanta-canvas",
            mouseControls: true,
            touchControls: true,
            minHeight: 200.00,
            minWidth: 200.00,
            scale: 1.00,
            scaleMobile: 1.00,
            color: 0x3b82f6,
            color2: 0x60a5fa,
            backgroundColor: 0x05070f,
            size: 2.50,
            spacing: 30.00
        })
    </script>

    <style>
        /* CSS reset to strip standard primitive look */
        .stApp { background: transparent !important; }
        div[data-testid="stVerticalBlock"] > div {
            background-color: transparent !important;
            padding: 0 !important;
            border: none !important;
            box-shadow: none !important;
        }

        /* High-End Glassmorphic Panels */
        .glass-panel {
            background: rgba(13, 18, 30, 0.75) !important;
            backdrop-filter: blur(24px) saturate(140%);
            -webkit-backdrop-filter: blur(24px) saturate(140%);
            border: 1px solid rgba(255, 255, 255, 0.07);
            border-radius: 24px;
            padding: 3rem;
            margin-bottom: 2.5rem;
            box-shadow: 0 30px 60px rgba(0, 0, 0, 0.4);
            transition: transform 0.4s cubic-bezier(0.165, 0.84, 0.44, 1);
        }
        .glass-panel:hover {
            transform: translateY(-5px);
            border-color: rgba(59, 130, 246, 0.35);
        }

        /* Typography & Custom Shadow Overrides */
        .gradient-title {
            font-size: 4.5rem !important;
            font-weight: 900 !important;
            color: #2563eb !important;
            background: none !important;
            -webkit-text-fill-color: #2563eb !important;
            letter-spacing: -0.03em;
            margin-bottom: 0.5rem !important;
            text-shadow: 0 4px 12px rgba(37, 99, 235, 0.15) !important;
        }
        .section-label {
            color: #3b82f6 !important;
            font-size: 2rem !important;
            font-weight: 800 !important;
            margin-bottom: 1.5rem !important;
            letter-spacing: -0.01em;
        }
        .partner-logo-box {
            background: rgba(255, 255, 255, 0.03);
            border: 1px dashed rgba(255, 255, 255, 0.1);
            border-radius: 16px;
            height: 100px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #64748b;
            font-weight: 600;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# Initialize Session State Data Ledger
if 'stock' not in st.session_state:
    st.session_state.stock = {
        "Pens": {"current": 145, "required": 500, "icon": "🖋️"},
        "Pencils": {"current": 90, "required": 400, "icon": "✏️"},
        "Notebooks": {"current": 42, "required": 300, "icon": "📓"},
        "Geometry Boxes": {"current": 15, "required": 150, "icon": "📐"}
    }
if 'monetary_balance' not in st.session_state:
    st.session_state.monetary_balance = 4500
if 'public_donors' not in st.session_state:
    st.session_state.public_donors = [
        {"Name": "Aarav Sharma", "Class": "BBA", "Items": "5x Pens"},
        {"Name": "Ananya Iyer", "Class": "B.Com", "Items": "2x Notebooks"},
        {"Name": "Rohan Verma", "Class": "BBA", "Items": "1x Geometry Box"}
    ]

# ==========================================
# PHASE 1: HERO DISPLAY (WELCOME & VISION)
# ==========================================
st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
if os.path.exists("logo.png"):
    st.image("logo.png", width=140)
st.markdown('<h1 class="gradient-title">1st – Welcome to Impact Initiative</h1>', unsafe_allow_html=True)
st.markdown("<p style='color:#94a3b8; font-size:1.3rem; margin-top:-0.5rem;'>Empowering education, inspiring structural change from an early stage.</p>", unsafe_allow_html=True)
st.markdown("---")
v1, v2 = st.columns(2)
with v1:
    st.markdown("<h3 style='color:#ffffff;'>🔮 Who are we? Our Vision</h3>", unsafe_allow_html=True)
    st.markdown("<p style='color:#94a3b8;'>Children need fundamental support structures and clear, consistent motivation from a very young age to grow serious about their educational journeys. We bridge the basic resource gaps to make sure no bright mind is left behind due to a lack of learning tools.</p>", unsafe_allow_html=True)
with v2:
    st.markdown("<h3 style='color:#ffffff;'>🤝 Why Impact Initiative? Our Mission</h3>", unsafe_allow_html=True)
    st.markdown("<p style='color:#94a3b8;'>By distributing critical resource kits, we inject dignity, focus, and modern engagement directly into daily schooling profiles. Our target is to build an unshakeable academic foundation before resource shortages limit potential.</p>", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# ==========================================
# PHASE 2: LIVE ITEMS HISTORY (STOCK INTERACTIVE CONTROLS)
# ==========================================
st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
st.markdown('<div class="section-label">2nd – Live Items History</div>', unsafe_allow_html=True)
st.write("Track our collection goals transparently. Your contributions directly update our live inventory balances below:")

cols = st.columns(4)
items_keys = list(st.session_state.stock.keys())
for idx, item in enumerate(items_keys):
    with cols[idx]:
        cur = st.session_state.stock[item]["current"]
        req = st.session_state.stock[item]["required"]
        ico = st.session_state.stock[item]["icon"]
        pct = min(int((cur / req) * 100), 100)
        st.markdown(
            f"""
            <div style="background:rgba(255,255,255,0.02); border:1px solid rgba(255,255,255,0.05); border-radius:16px; padding:1.5rem; text-align:center;">
                <span style="font-size:2rem;">{ico}</span>
                <h4 style="color:#fff; margin:0.5rem 0 0 0;">{item}</h4>
                <h3 style="color:#3b82f6; margin:0.2rem 0;">{cur} <span style="color:#475569; font-size:1rem;">/ {req}</span></h3>
                <div style="background:rgba(255,255,255,0.1); border-radius:10px; height:6px; width:100%;"><div style="background:#3b82f6; width:{pct}%; height:100%; border-radius:10px;"></div></div>
                <p style="color:#ef4444; font-size:0.85rem; margin-top:0.5rem; font-weight:600;">⚠️ Need {req - cur} More</p>
            </div>
            """, unsafe_allow_html=True
        )

st.markdown("<br>", unsafe_allow_html=True)
st.write("### 🛍️ Configure Your Custom Contribution")
st.info("💡 High-Tech Cart Filter: To maintain clean logical batches, you can allocate item quantities for up to TWO unique resource streams per pledge transaction.")
selected_items = st.multiselect("Choose up to 2 items to donate:", items_keys, max_selections=2)

cart_totals = 0
items_pledged_string_list = []

# ==========================================
# PHASE 3: SECURE CHECKOUT SCANNER ENGINE
# ==========================================
st.markdown('<div class="section-label">3rd – Secured Financial Portal (Price Calculated QR)</div>', unsafe_allow_html=True)
p1, p2 = st.columns([1, 1.2])

if selected_items:
    with p1:
        st.write("#### Quantities Selection Panel via Steppers")
        for chosen_item in selected_items:
            qty = st.number_input(f"Units of {chosen_item}:", min_value=1, max_value=10, value=1, step=1, key=f"cart_{chosen_item}")
            cost = qty * PRICE_MATRIX[chosen_item]
            cart_totals += cost
            items_pledged_string_list.append(f"{qty}x {chosen_item}")
            st.caption(f"Estimated Valuation: ₹{cost} (Base: ₹{PRICE_MATRIX[chosen_item]}/unit)")
        
        st.markdown(f"### Total Calculated: `₹{cart_totals}`")
        st.caption("Value bound constraint configuration: Min ₹20 | Max ₹500")
        
        if cart_totals < 20 or cart_totals > 500:
            st.error(f"⚠️ Transaction Halted: Cart total is ₹{cart_totals}. Value bounds must fall between ₹20 and ₹500 to unlock secure checkout.")
            allowed_to_submit = False
        else:
            st.success("✅ Price range verified. Scan or tap to send funds safely:")
            allowed_to_submit = True
            UPI_ID = "impactinitiative@upi"
            secure_url = f"upi://pay?pa={UPI_ID}&pn=ImpactInitiative&am={cart_totals}&cu=INR"
            st.link_button("📲 Launch Secure Mobile UPI App", secure_url, use_container_width=True)
            if os.path.exists("payment_qr.png"):
                st.image("payment_qr.png", caption=f"Scan to remit exactly ₹{cart_totals}", width=160)
else:
    with p1:
        st.warning("🛒 Cart is empty. Select items from the box above to generate your custom payment scanner code.")
        allowed_to_submit = False

with p2:
    st.write("#### 🔒 Encrypted Verification Ledger Upload (Private)")
    st.caption("Upload your payment screenshot below. This is hidden from the public view and goes directly to our internal board audit ledger.")
    uploaded_ss = st.file_uploader("Drop payment screenshot here:", type=["png", "jpg", "jpeg"])
    
    st.write("#### Donor Profile Mapping")
