import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import streamlit as st
import pandas as pd
import random
import pydeck as pdk
from models.predict import predict_text
from streamlit_autorefresh import st_autorefresh


DARK_CSS = """
<style>
html {
    scroll-behavior: smooth;
}
.incident-card {
    background: linear-gradient(135deg, #1b0f2e, #12081f);
    padding: 16px;
    border-radius: 14px;
    margin-bottom: 14px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.35);
}
.incident-title {
    font-size: 16px;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 6px;
}
.incident-summary {
    font-size: 13px;
    color: #d6d6d6;
    margin-top: 10px;
    line-height: 1.5;
}
.badge {
    display: inline-block;
    padding: 4px 10px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 700;
    margin-right: 6px;
}
.badge.malware { background: #fb5607; color: #fff; }
.badge.phishing { background: #ffbe0b; color: #000; }
.badge.ransomware { background: #ff006e; color: #fff; }
.badge.other { background: #8338ec; color: #fff; }

.badge.sev-critical { background: #d00000; }
.badge.sev-high { background: #ff7b00; }
.badge.sev-medium { background: #ffd166; color:#000; }
.priority-pill {
    background: rgba(255,255,255,0.15);
    color: #fff;
    padding: 4px 10px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 700;
}
body { background-color: #0f0617; }
.main { background-color: #0f0617; }
.sidebar .sidebar-content { background-color: #12091f; }
h1, h2, h3, h4 { color: #e5e5e5; }
.hero {
    background: radial-gradient(circle at top left, #3a0ca3, #0f0617 60%);
    padding: 40px;
    border-radius: 20px;
    box-shadow: 0 0 40px rgba(114,9,183,0.35);
}
.metric-card {
    background: rgba(114,9,183,0.15);
    backdrop-filter: blur(12px);
    padding: 16px 18px;
    border-radius: 14px;
    color: #ffffff;
    box-shadow: inset 0 0 0 1px rgba(255,255,255,0.08);
}
.metric-card h2 {
    margin: 6px 0 0 0;
    font-size: 28px;
}
.metric-label {
    font-size: 13px;
    opacity: 0.8;
}
.section {
    background-color: #140b24;
    padding: 20px;
    border-radius: 15px;
}
.hero-title {
    font-size: 34px;
    font-weight: 800;
    color: #ffffff;
}
.hero-subtitle {
    color: #c7b8ff;
    font-size: 15px;
    margin-top: 6px;
}
.hero-badge {
    display: inline-block;
    margin-top: 12px;
    padding: 6px 14px;
    border-radius: 20px;
    background: rgba(255,255,255,0.15);
    color: #ffffff;
    font-size: 12px;
}
.badge {
    padding: 6px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: bold;
}
/* Severity Badges */
.sev-critical { background-color: #ff0033; color: white; }
.sev-high { background-color: #ff7b00; color: white; }
.sev-medium { background-color: #ffcc00; color: black; }
.sev-low { background-color: #2ecc71; color: white; }
/* Priority pill */
.priority-pill {
    display: inline-block;
    padding: 4px 10px;
    border-radius: 12px;
    font-size: 11px;
    font-weight: bold;
    background: rgba(255,255,255,0.15);
    margin-left: 8px;
}
.phishing { background-color: #ffbe0b; color: black; }
.malware { background-color: #fb5607; color: white; }
.ransomware { background-color: #ff006e; color: white; }
.other { background-color: #8338ec; color: white; }
</style>
"""
LIGHT_CSS = """
<style>
body { background-color: #f5f6fa; }
.main { background-color: #f5f6fa; }
.sidebar .sidebar-content { background-color: #ffffff; }
h1, h2, h3, h4 { color: #1e1e2f; }
.hero {
    
    background: radial-gradient(circle at top left, #3a0ca3, #0f0617 60%);
    padding: 40px;
    border-radius: 20px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.08);
}
.metric-card {
    background: rgba(114,9,183,0.15);
    backdrop-filter: blur(12px);
    padding: 16px 18px;
    border-radius: 14px;
    color: #ffffff;
    box-shadow: inset 0 0 0 1px rgba(255,255,255,0.08);
}
.metric-card h2 {
    margin: 6px 0 0 0;
    font-size: 28px;
}
.metric-label {
    font-size: 13px;
    opacity: 0.8;
}
.section {
    background-color: #ffffff;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
}
.hero-title {
    font-size: 34px;
    font-weight: 800;
    color: #1e1e2f;
}
.hero-subtitle {
    color: #555;
    font-size: 15px;
    margin-top: 6px;
}
.hero-badge {
    display: inline-block;
    margin-top: 12px;
    padding: 6px 14px;
    border-radius: 20px;
    background: #ececff;
    color: #1e1e2f;
    font-size: 12px;
}
.badge {
    padding: 6px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: bold;
}
.incident-card {
    border-left: 4px solid rgba(255,255,255,0.2);
}
.incident-card .phishing { border-color: #ffbe0b; }
.incident-card .malware { border-color: #fb5607; }
.incident-card .ransomware { border-color: #ff006e; }
.phishing { background-color: #ffbe0b; color: black; }
.malware { background-color: #fb5607; color: white; }
.ransomware { background-color: #ff006e; color: white; }
.other { background-color: #8338ec; color: white; }
</style>
"""
# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Cyber Threat Intelligence",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------- CUSTOM CSS ----------
@st.cache_data(ttl=300)  # refresh cache every 5 minutes
def load_incidents():
    return pd.read_csv("data/processed/incidents_live.csv")


df = load_incidents()
df = df.sort_values("collected_at", ascending=False)
df = df[df["severity"].isin(["critical", "high"])]
df["collected_at"] = pd.to_datetime(df["collected_at"], errors="coerce", utc=True)


def attach_fake_geo(df):
    hotspots = [
        (37.7749, -122.4194),  # USA
        (51.5074, -0.1278),  # UK
        (28.6139, 77.2090),  # India
        (52.5200, 13.4050),  # Germany
        (35.6895, 139.6917),  # Japan
        (48.8566, 2.3522),  # France
        (1.3521, 103.8198),  # Singapore
        (-33.8688, 151.2093),  # Australia
    ]

    df = df.copy()
    df["lat"] = [random.choice(hotspots)[0] for _ in range(len(df))]
    df["lon"] = [random.choice(hotspots)[1] for _ in range(len(df))]
    return df


geo_df = attach_fake_geo(df)

# Threat-wise colors (RGBA)
THREAT_COLORS = {
    "phishing": [255, 190, 11, 160],  # yellow
    "malware": [251, 86, 7, 160],  # orange
    "ransomware": [255, 0, 110, 180],  # red/pink
    "other": [131, 56, 236, 160],  # purple
}
geo_df["color"] = geo_df["label"].map(THREAT_COLORS)

# Threat-wise severity radius
THREAT_RADIUS = {
    "phishing": 140000,
    "malware": 160000,
    "ransomware": 220000,
    "other": 100000,
}
geo_df["radius"] = geo_df["label"].map(THREAT_RADIUS)
total_incidents = len(df)
malware_count = len(df[df["label"] == "malware"])
phishing_count = len(df[df["label"] == "phishing"])
ransomware_count = len(df[df["label"] == "ransomware"])

# ---------- SIDEBAR ----------

st.sidebar.markdown("## 🛡️ CTI Platform")
st.sidebar.caption("Advanced Cyber Threat Intelligence")
st.sidebar.markdown("Advanced Cyber Threat Intelligence")
menu = st.sidebar.radio(
    "Navigation", ["Dashboard", "Incidents", "Analytics", "AI Prediction"]
)
theme_mode = st.sidebar.toggle("🌗 Dark Mode", value=True)
if theme_mode:
    st.markdown(DARK_CSS, unsafe_allow_html=True)
else:
    st.markdown(LIGHT_CSS, unsafe_allow_html=True)
st_autorefresh(interval=300000, key="live_refresh")  # 5 minutes

# ---------- HEADER ----------

st.markdown(
    """
    <div class="hero">
        <div class="hero-title">🛡️ Cyber Threat Intelligence Platform</div>
        <div class="hero-subtitle">
            AI-powered global cyber threat monitoring & analysis
        </div>
        <div class="hero-badge">
            SOC-ready • Real-time • Scalable
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
last_updated = pd.to_datetime(df["collected_at"], errors="coerce").max()

st.markdown(
    f"""
    <div style="
        display:flex;
        align-items:center;
        gap:12px;
        margin-bottom:12px;
    ">
        <span style="
            background:#ff0033;
            color:white;
            padding:4px 10px;
            border-radius:14px;
            font-size:12px;
            font-weight:700;
        ">LIVE 🔴</span>
        <span style="opacity:0.8;font-size:13px">
            Last updated: {last_updated}
        </span>
    </div>
    """,
    unsafe_allow_html=True,
)

# ===== PAGE SWITCH =====
if menu == "Dashboard":
    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("## 🌍 Global Cyber Threat Map")
    st.caption("Threat size = severity | Color = threat type | Hover to inspect")
    st.caption("Simulated global distribution (geo-ready for real-time data)")
    layer = pdk.Layer(
        "ScatterplotLayer",
        data=geo_df,
        get_position="[lon, lat]",
        get_radius="radius",
        get_fill_color="color",
        get_line_color=[255, 255, 255, 80],
        line_width_min_pixels=1,
        stroked=True,
        filled=True,
        pickable=True,
        auto_highlight=True,
        opacity=0.85,
    )
    view_state = pdk.ViewState(
        latitude=20,
        longitude=0,
        zoom=1,
        pitch=0,
    )
    st.pydeck_chart(
        pdk.Deck(
            layers=[layer],
            initial_view_state=view_state,
            tooltip={"text": "Threat: {label}\nTitle: {title}"},
        )
    )
    st.markdown("<br>", unsafe_allow_html=True)

    # ---------- TOP METRICS (PLACEHOLDERS) ----------
if menu == "Dashboard":
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(
            f"""<div class="metric-card"><div class="metric-label">Total Incidents</div><h2>{total_incidents}</h2></div>
                """,
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f"""<div class="metric-card"><div class="metric-label">Malware</div><h2>{malware_count}</h2></div>
                """,
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown(
            f"""<div class="metric-card"><div class="metric-label">Phishing</div><h2>{phishing_count}</h2></div>
                """,
            unsafe_allow_html=True,
        )
    with col4:
        st.markdown(
            f"""<div class="metric-card"><div class="metric-label">Ransomware</div><h2>{ransomware_count}</h2></div>
                """,
            unsafe_allow_html=True,
        )

    # ---------- MAIN SECTIONS ----------

left, right = st.columns([2, 1])
st.markdown("<hr>", unsafe_allow_html=True)
with left:
    st.markdown(
        """
    <div class="card">
        <h3>📰 Live Incident Feed</h3>
    </div>
        """,
        unsafe_allow_html=True,
    )

    MAX_FEED = 50   # ya 30

    for _, row in df.head(MAX_FEED).iterrows():
        severity = row.get("severity", "medium")
        priority = row.get("priority", "P3")
        label = row["label"]

        st.markdown(
            f"""
            <div class="incident-card">
                <div class="incident-title">{row['title']}</div>
                <span class="badge {label}">{label.upper()}</span>
                <span class="badge sev-{severity}">{severity.upper()}</span>
                <span class="priority-pill">{priority}</span>
                <div class="incident-summary">
                        {row['summary'][:180]}...
                </div>
            </div>
             """,
            unsafe_allow_html=True,
        )

        # ✅ SUMMARY — TEXT ONLY

        st.markdown("</div></div>", unsafe_allow_html=True)
        st.markdown("<hr>", unsafe_allow_html=True)
        with right:
            st.markdown(
                """
            <div class="card">
                <h3>📊 Threat Analytics</h3>
            </div>
            """,
                unsafe_allow_html=True,
            )
            st.markdown(
                "<div class='card' style='margin-top:12px'>", unsafe_allow_html=True
            )
            st.markdown("**Threat Distribution**")
            st.bar_chart(df["label"].value_counts())
            st.markdown("</div>", unsafe_allow_html=True)
            st.markdown("---")

            # --- Trend Over Time ---
            st.markdown("**Incident Trend (Daily)**")
            trend_df = df.dropna(subset=["collected_at"]).copy()
            if not trend_df.empty:
                trend_df["date"] = trend_df["collected_at"].astype(str).str[:10]
                daily_counts = trend_df.groupby("date").size()
                st.line_chart(daily_counts)
            else:
                st.caption("Not enough date data for trend yet.")

            st.markdown("</div>", unsafe_allow_html=True)
        st.markdown("<hr>", unsafe_allow_html=True)

    ##########
if menu == "AI Prediction":
    st.markdown("## 🧠 AI Threat Prediction")
    st.markdown(
        "<div class='section'>Paste any cyber-related text below and let AI classify the threat.</div>",
        unsafe_allow_html=True,
    )
    user_input = st.text_area(
        "Incident / Alert Text",
        height=180,
        placeholder="Example: A phishing campaign targeting banking users was detected...",
    )
    if st.button("🔮 Predict Threat"):
        if user_input.strip() == "":
            st.warning("Please enter some text.")
        else:
            prediction = predict_text(user_input)

            color_class = prediction.lower()

            st.markdown(
                f"""
                <div class="section">
                    <h3>Prediction Result</h3>
                    <span class="badge {color_class}">
                        {prediction.upper()}
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )
elif menu == "Incidents":
    st.markdown("## 📰 All Incidents")
    st.dataframe(df[["title", "label", "summary"]])
elif menu == "Analytics":
    st.markdown("## 📊 Threat Analytics")
    st.bar_chart(df["label"].value_counts())
elif menu == "AI Prediction":
    st.markdown("## 🧠 AI Threat Prediction")
