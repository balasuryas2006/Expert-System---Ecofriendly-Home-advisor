import streamlit as st
import time

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="EcoHome | Smart Advisor",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -----------------------------
# CUSTOM CSS & ANIMATIONS
# -----------------------------
# We inject custom CSS to style the app, creating cards, shadows, and animations.
st.markdown("""
    <style>
        /* Global Background */
        .stApp {
            background: linear-gradient(to bottom right, #f0fdf4, #dcfce7);
        }

        /* Hide Streamlit Default Elements */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header[data-testid="stHeader"] {display: none;}
        div[data-testid="stToolbar"] {display: none;}

        /* Custom Title Styling */
        .main-title {
            text-align: center;
            font-size: 3.5rem;
            font-weight: 800;
            color: #166534;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        }
        .sub-title {
            text-align: center;
            font-size: 1.2rem;
            color: #15803d;
            margin-bottom: 40px;
        }

        /* Card Container Styling */
        .css-card {
            background-color: white;
            padding: 25px;
            border-radius: 20px;
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
            margin-bottom: 20px;
            border: 1px solid #f0fdf4;
            transition: transform 0.2s;
        }
        .css-card:hover {
            transform: translateY(-5px);
        }
        
        /* Section Headers */
        .section-header {
            font-size: 1.5rem;
            font-weight: 700;
            color: #166534;
            margin-bottom: 15px;
            border-bottom: 2px solid #bbf7d0;
            padding-bottom: 5px;
        }

        /* Custom Button Styling */
        div.stButton > button {
            width: 100%;
            background: linear-gradient(90deg, #16a34a 0%, #15803d 100%);
            color: white;
            font-weight: bold;
            border: none;
            padding: 15px 30px;
            border-radius: 12px;
            font-size: 18px;
            transition: all 0.3s ease;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        div.stButton > button:hover {
            background: linear-gradient(90deg, #15803d 0%, #14532d 100%);
            transform: scale(1.02);
            box-shadow: 0 10px 15px rgba(0,0,0,0.2);
            color: white;
        }

        /* Recommendation Box Styling */
        .rec-box {
            background-color: #fff7ed; /* Orange tint for warnings */
            border-left: 6px solid #f97316;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 10px;
            color: #9a3412;
            font-weight: 500;
            animation: fadeIn 0.8s;
        }
        .success-box {
            background-color: #f0fdf4;
            border-left: 6px solid #22c55e;
            padding: 20px;
            border-radius: 8px;
            color: #15803d;
            font-weight: bold;
            text-align: center;
            animation: fadeIn 0.8s;
        }

        /* Animations */
        @keyframes fadeIn {
            0% { opacity: 0; transform: translateY(20px); }
            100% { opacity: 1; transform: translateY(0); }
        }
        
        /* Progress Bar Color Override */
        .stProgress > div > div > div > div {
            background-color: #16a34a;
        }
    </style>
""", unsafe_allow_html=True)

# -----------------------------
# HEADER SECTION
# -----------------------------
st.markdown("<div class='main-title'>🌿 EcoHome Advisor</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Optimize your home for a sustainable future.</div>", unsafe_allow_html=True)

# -----------------------------
# MAIN INPUT FORM (Layout with Columns)
# -----------------------------

# Create two columns for the input sections
col1, col2 = st.columns([1, 1], gap="medium")

with col1:
    st.markdown('<div class="css-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-header">⚡ Energy & Home</div>', unsafe_allow_html=True)
    
    c1, c2 = st.columns(2)
    with c1:
        house_type = st.selectbox("🏠 House Type", ["Apartment", "Individual House", "Villa"])
        people = st.number_input("👨‍👩‍👧‍👦 Residents", min_value=1, step=1, value=3)
    with c2:
        appliance = st.selectbox("❄️ Main Appliance", ["Fan", "AC", "Fridge"])
        electricity_hours = st.slider("💡 Daily Electricity Usage (Hrs)", 1, 24, 5)

    st.markdown("---")
    st.markdown("**Sustainability Features:**")
    kc1, kc2 = st.columns(2)
    with kc1:
        led = st.checkbox("✅ Using LED Lights")
    with kc2:
        solar = st.checkbox("☀️ Solar Panels Installed")
        
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="css-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-header">💧 Water & Waste</div>', unsafe_allow_html=True)
    
    water_usage = st.number_input("🚿 Daily Water Usage (Liters)", min_value=0, step=10, value=100)
    rainwater = st.radio("🌧️ Rainwater Harvesting", ["No", "Yes"], horizontal=True)
    
    st.markdown("---")
    st.markdown("**Waste Segregation Habits:**")
    
    wc1, wc2, wc3 = st.columns(3)
    with wc1:
        wet = st.checkbox("🍏 Wet")
    with wc2:
        dry = st.checkbox("📦 Dry")
    with wc3:
        plastic = st.checkbox("🥤 Plastic")
        
    compost = st.selectbox("🍂 Do you compost at home?", ["No", "Yes"])
    st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# LOGIC & CALCULATION
# -----------------------------
recommendations = []
eco_score = 100

# Logic Block
if electricity_hours > 6:
    recommendations.append("Reduce daily electricity usage to below 6 hours.")
    eco_score -= 10
if not led:
    recommendations.append("Switch to LED bulbs to reduce consumption by 70%.")
    eco_score -= 10
if not solar:
    recommendations.append("Consider installing rooftop solar panels.")
    eco_score -= 10
if water_usage > 120:
    recommendations.append("Reduce water usage to under 120L per day.")
    eco_score -= 10
if rainwater == "No":
    recommendations.append("Install a rainwater harvesting system.")
    eco_score -= 10
if not (wet and dry and plastic):
    recommendations.append("Practice complete waste segregation (Wet, Dry, Plastic).")
    eco_score -= 15
if compost == "No":
    recommendations.append("Start composting organic waste at home.")
    eco_score -= 10

# Ensure score doesn't drop below 0
eco_score = max(0, eco_score)

# -----------------------------
# ACTION BUTTON
# -----------------------------
st.markdown("<br>", unsafe_allow_html=True)
col_spacer, col_btn, col_spacer2 = st.columns([1, 2, 1])

with col_btn:
    analyze_btn = st.button("✨ Generate Eco-Report ✨")

# -----------------------------
# RESULTS DISPLAY
# -----------------------------
if analyze_btn:
    # Add a small delay for "processing" feel
    with st.spinner("Analyzing your household data..."):
        time.sleep(0.8)

    st.markdown("---")
    
    # Create columns for Score vs Recommendations
    res_col1, res_col2 = st.columns([1, 2])

    # 1. SCORE CARD
    with res_col1:
        st.markdown('<div class="css-card" style="text-align:center;">', unsafe_allow_html=True)
        st.markdown(f"<h3 style='margin:0; color:#555;'>Eco Score</h3>", unsafe_allow_html=True)
        
        # Dynamic Color for Score
        score_color = "#ef4444" # Red
        if eco_score >= 80: score_color = "#22c55e" # Green
        elif eco_score >= 50: score_color = "#f59e0b" # Orange

        st.markdown(f"<h1 style='font-size: 80px; margin:0; color:{score_color};'>{eco_score}</h1>", unsafe_allow_html=True)
        st.markdown("<b>/ 100</b>", unsafe_allow_html=True)
        
        # Progress Bar
        st.progress(eco_score)
        
        # Gamification
        if eco_score == 100:
            st.balloons()
            st.markdown("🌟 **Perfect! You are an Eco-Warrior!** 🌟")
        elif eco_score >= 80:
            st.markdown("🌿 **Great job! Just a few tweaks needed.**")
        elif eco_score >= 50:
            st.markdown("⚠️ **Good start, but room for improvement.**")
        else:
            st.markdown("🚨 **Action needed! See recommendations.**")
            
        st.markdown('</div>', unsafe_allow_html=True)

    # 2. RECOMMENDATIONS LIST
    with res_col2:
        st.markdown('<div class="css-card">', unsafe_allow_html=True)
        st.subheader("📋 Personalized Recommendations")
        
        if len(recommendations) == 0:
            st.markdown("""
                <div class="success-box">
                    🎉 Outstanding! Your home is following best eco-friendly practices. 
                    Keep up the good work!
                </div>
            """, unsafe_allow_html=True)
            st.snow() # Celebration animation
        else:
            for rec in recommendations:
                st.markdown(f"""
                    <div class="rec-box">
                        🚀 {rec}
                    </div>
                """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
