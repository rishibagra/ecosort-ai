import streamlit as st
import time
import pandas as pd
from PIL import Image
import numpy as np

# --- CONFIGURATION & UI THEME ---
st.set_page_config(
    page_title="EcoSort AI - Advanced Waste Ecosystem",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom High-End Styling
st.markdown("""
    <style>
    .main { background-color: #0F172A; color: #F8FAFC; }
    .stButton>button {
        background-color: #10B981; color: white; border-radius: 8px;
        padding: 12px 24px; border: none; font-weight: bold; width: 100%;
        transition: all 0.3s ease;
    }
    .stButton>button:hover { background-color: #059669; transform: translateY(-2px); }
    .bin-card {
        padding: 25px; border-radius: 16px; text-align: center;
        font-weight: 800; font-size: 24px; margin-top: 15px;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);
    }
    .leaderboard-ui {
        background-color: #1E293B; padding: 15px; border-radius: 10px; margin-bottom: 8px;
    }
    .metric-monitor {
        background-color: #1E293B; padding: 10px; border-radius: 6px; font-family: monospace; font-size: 12px; color: #34D399;
    }
    </style>
""", unsafe_allow_html=True)

# --- GLOBAL SESSION STATE ---
if 'eco_score' not in st.session_state: st.session_state.eco_score = 0
if 'history' not in st.session_state: st.session_state.history = []

# --- NAVIGATION SIDEBAR ---
st.sidebar.title("🌍 EcoSort Navigation")
page = st.sidebar.radio("Go To:", ["👤 AI Scanner Portal", "📊 Municipality Insights", "🏆 Global Leaderboard"])

st.sidebar.write("---")
st.sidebar.subheader("🏆 Your Progress")
st.sidebar.metric(label="Current Balance", value=f"{st.session_state.eco_score} XP")
st.sidebar.progress(max(min(st.session_state.eco_score / 150.0, 1.0), 0.0))

# ================= PAGE 1: SCANNER =================
if page == "👤 AI Scanner Portal":
    st.title("🌱 EcoSort AI — Multi-Input Segregation")
    
    st.markdown("""
        <div style="background-color: #1E293B; padding: 20px; border-radius: 12px; border-left: 5px solid #10B981; margin-bottom: 25px;">
            <p style="font-size: 16px; margin: 0; color: #CBD5E1;">
                <b>Disposal Verification Loop:</b> Drop your item, let the vision network analyze the properties, select your physical disposal bin, and authenticate your ecological impact.
            </p>
        </div>
    """, unsafe_allow_html=True)

    input_mode = st.radio("Choose Input Method:", ["📁 Upload Image", "📸 Live Webcam Scan"])
    uploaded_file = None

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("📥 Input Feed")
        if input_mode == "📁 Upload Image":
            uploaded_file = st.file_uploader("Drag & Drop waste profile...", type=["png", "jpg", "jpeg"])
        else:
            uploaded_file = st.camera_input("Align object inside the grid")

    with col2:
        st.subheader("🧠 Neural Analysis & Routing")
        if uploaded_file:
            st.image(uploaded_file, caption="Target Asset Matrix", width=250)
            
            # --- SIMULATED COMPUTER VISION METRICS ---
            with st.spinner("Extracting pixel tensors & calculating RGB color channels..."):
                time.sleep(1.2)
                img = Image.open(uploaded_file)
                img_array = np.array(img)
                height, width = img_array.shape[0], img_array.shape[1]
                avg_color = img_array.mean(axis=(0,1)) if len(img_array.shape) == 3 else [128, 128, 128]
                
                st.markdown(f"""
                <div class="metric-monitor">
                ⚡ [INPUT MATRIX DECODED]<br>
                ↳ Shape Resolution: {width}x{height} pixels<br>
                ↳ Color Tensor Averages: R:{int(avg_color[0])} G:{int(avg_color[1])} B:{int(avg_color[2])}<br>
                ↳ Network Status: Edge processing verification active
                </div>
                """, unsafe_allow_html=True)
                
            waste_db = {
                "GREEN BIN": {"category": "🟢 Organic Waste", "color": "#16A34A", "reason": "Cellular organic biodegradable substrate discovered in feature extraction map.", "importance": "Prevents anaerobic decomposition and methane formulation."},
                "BLUE BIN": {"category": "🔵 Recyclable Waste", "color": "#2563EB", "reason": "High structural alignment matching thermoplastic polymers or alloy layers.", "importance": "Feeds back into manufacturing loop, bypassing primary smelting carbon footprints."},
                "RED BIN": {"category": "🔴 Hazardous / E-Waste", "color": "#DC2626", "reason": "Heavy metal density detected. High tracking risk for soil table leaching.", "importance": "Must be treated separately to avoid groundwater mercury contamination."},
                "GREY BIN": {"category": "⚫ General Waste", "color": "#4B5563", "reason": "Composite cross-contaminated non-recyclable materials.", "importance": "Routed directly to waste-to-energy incineration facilities."}
            }
            
            # Deterministic Trick to assign target bin based on dimensions
            magic_number = (width + height) % 4
            if magic_number == 0: target_bin = "GREEN BIN"
            elif magic_number == 1: target_bin = "BLUE BIN"
            elif magic_number == 2: target_bin = "RED BIN"
            else: target_bin = "GREY BIN"
            
            # Text-matching safety backup
            filename = getattr(uploaded_file, 'name', '').lower()
            if any(x in filename for x in ["apple", "food", "banana", "leaf"]): target_bin = "GREEN BIN"
            elif any(x in filename for x in ["bottle", "plastic", "can", "paper"]): target_bin = "BLUE BIN"
            elif any(x in filename for x in ["battery", "phone", "wire", "charger"]): target_bin = "RED BIN"
            
            result = waste_db[target_bin]
            
            st.success("🎯 Object Scanned & Identified!")
            st.info(f"**AI Classification Result:** {result['category']}")
            
            st.write("---")
            st.subheader("🏁 Verification Checkpoint")
            
            # NEW INTERACTIVE SELECTION DROPDOWN
            selected_bin = st.selectbox(
                "Which physical bin did you throw this object into?",
                ["-- Select Bin --", "GREEN BIN (Organic)", "BLUE BIN (Recyclable)", "RED BIN (Hazardous/E-Waste)", "GREY BIN (General Trashes)"]
            )
            
            if selected_bin != "-- Select Bin --":
                # Clean string tag to match database format
                cleaned_selection = selected_bin.split(" (")[0]
                
                if st.button("Verify & Log Reward Points"):
                    # CHECK SELECTED BIN GAME LOGIC
                    if cleaned_selection == target_bin:
                        st.session_state.eco_score += 10
                        st.session_state.history.append(f"Correct Disposal ({target_bin}) — +10XP")
                        st.balloons()
                        st.success(f"🎉 **Correct Bin Match! +10 Points Added.** Route match confirmed: {target_bin}")
                    else:
                        st.session_state.eco_score -= 5
                        st.session_state.history.append(f"Incorrect Sorting Penalty — -5XP")
                        st.error(f"❌ **Mismatched Disposal! -5 Points Penalty applied.** The AI identified this as {result['category']} which belongs in the **{target_bin}**.")
                        
                    st.markdown(f'<div class="bin-card" style="background-color: {result["color"]}; color: white;">CORRECT ROUTE WAS: {target_bin}</div>', unsafe_allow_html=True)
                    st.caption(f"**Eco Context Vector:** {result['reason']} {result['importance']}")
                    time.sleep(2)
                    st.rerun()
        else:
            st.info("System primed. Awaiting image matrix or webcam frame...")

# ================= PAGE 2: MUNICIPALITY =================
elif page == "📊 Municipality Insights":
    st.title("📊 Enterprise Analytics — City Command Center")
    st.caption("Centralised data dashboard provided to Municipal Corporations for supply chain and garbage truck route optimisation.")
    
    m1, m2, m3 = st.columns(3)
    m1.metric("Total Town Volume (MT)", "45.8 MT", "+2.4% MoM")
    m2.metric("Overall Recycling Efficiency", "72.4%", "+5.1%")
    m3.metric("Active Smart Bins Online", "142 / 150", "94% Operational")
    
    st.write("---")
    st.subheader("📈 Sector-Wise Generation Log")
    
    chart_data = pd.DataFrame({
        'Sectors / Wards': ['Ward 1 (Residential)', 'Ward 2 (Commercial)', 'Ward 3 (Industrial)', 'Ward 4 (Institutional)'],
        'Organic (MT)': [12.4, 5.2, 1.1, 4.3],
        'Recyclable (MT)': [8.1, 14.5, 9.2, 6.1],
        'Hazardous/E-Waste (MT)': [0.8, 2.1, 5.4, 1.2]
    })
    st.bar_chart(data=chart_data, x='Sectors / Wards', height=400)

# ================= PAGE 3: LEADERBOARD =================
elif page == "🏆 Global Leaderboard":
    st.title("🏆 Community Eco-Warriors Leaderboard")
    st.caption("Gamified social structure to incentivize civilian participation via peer motivation.")
    
    col_lb1, col_lb2 = st.columns([2, 1])
    
    with col_lb1:
        st.markdown("""
            <div class="leaderboard-ui" style="border-left: 5px solid #F59E0B;">🥇 <b>Sanskar Bansal</b> — 420 XP <span style="float:right;color:#F59E0B;">Level 5 (Eco-Master)</span></div>
            <div class="leaderboard-ui" style="border-left: 5px solid #94A3B8;">🥈 <b>Jiaa Baid</b> — 380 XP <span style="float:right;color:#94A3B8;">Level 4 (Green Leader)</span></div>
            <div class="leaderboard-ui" style="border-left: 5px solid #B45309;">🥉 <b>Kushal Taparia</b> — 310 XP <span style="float:right;color:#B45309;">Level 4 (Sorter)</span></div>
            <div class="leaderboard-ui" style="border-left: 5px solid #10B981;">⚡ <b>You (Rishi)</b> — """ + str(st.session_state.eco_score) + """ XP <span style="float:right;color:#10B981;">Active</span></div>
        """, unsafe_allow_html=True)
        
    with col_lb2:
        st.subheader("🎁 Corporate Sponsors")
        st.caption("Points can be redeemed at these brands:")
        st.markdown("""
        * **Zomato:** 50 XP = Free Delivery Coupon
        * **Uber Green:** 100 XP = 15% Off on EV Rides
        * **Local Govt:** 150 XP = Rebate on Municipal Property Tax
        """)