# dashboard/app.py
import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)
import sys
import os
import random
import streamlit as st
import pandas as pd
import pydeck as pdk
from streamlit_autorefresh import st_autorefresh
from ml.predict_threat import predict_threat

# ------------------------------------------------------------------
# PATH FIX
# ------------------------------------------------------------------
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# ------------------------------------------------------------------
# PAGE CONFIG
# ------------------------------------------------------------------
st.set_page_config(
    page_title="Cyber Threat Intelligence",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ------------------------------------------------------------------
# CSS
# ------------------------------------------------------------------
DARK_CSS = """
<style>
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

# ------------------------------------------------------------------
# DATA LOADING
# ------------------------------------------------------------------
@st.cache_data(ttl=300)
def load_incidents():
    df = pd.read_csv("data/processed/incidents_live.csv")
    df["collected_at"] = pd.to_datetime(df["collected_at"], errors="coerce", utc=True)
    return df


df = load_incidents()
df = df.sort_values("collected_at", ascending=False)
df = df[df["severity"].isin(["critical", "high"])]

# LIMIT FEED (PERFORMANCE)
MAX_FEED = 30
df_feed = df.head(MAX_FEED)

# ------------------------------------------------------------------
# SIDEBAR
# ------------------------------------------------------------------
st.sidebar.markdown("## 🛡️ CTI Platform")
st.sidebar.caption("Advanced Cyber Threat Intelligence")

menu = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Incidents", "Analytics", "AI Prediction"],
)

theme_mode = st.sidebar.toggle("🌗 Dark Mode", value=True)
if theme_mode:
    st.markdown(DARK_CSS, unsafe_allow_html=True)
else:
    st.markdown(LIGHT_CSS, unsafe_allow_html=True)

st_autorefresh(interval=300000, key="auto_refresh")

# ------------------------------------------------------------------
# HEADER
# ------------------------------------------------------------------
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


# ==================================================================
# DASHBOARD
# ==================================================================
if menu == "Dashboard":

    # ---------------- MAP ----------------
    st.subheader("🌍 Global Threat Map")

    def attach_fake_geo(data):
        hotspots = [
            (37.7749, -122.4194),
            (51.5074, -0.1278),
            (28.6139, 77.2090),
            (52.5200, 13.4050),
        ]
        d = data.copy()
        d["lat"] = [random.choice(hotspots)[0] for _ in range(len(d))]
        d["lon"] = [random.choice(hotspots)[1] for _ in range(len(d))]
        return d

    geo_df = attach_fake_geo(df_feed)

    layer = pdk.Layer(
        "ScatterplotLayer",
        data=geo_df,
        get_position="[lon, lat]",
        get_radius=150000,
        get_fill_color=[255, 86, 7, 160],
        pickable=True,
    )

    st.pydeck_chart(
        pdk.Deck(
            layers=[layer],
            initial_view_state=pdk.ViewState(latitude=20, longitude=0, zoom=1),
        )
    )

    st.markdown("---")

    # ---------------- METRICS ----------------
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Incidents", len(df))
    col2.metric("Malware", len(df[df["label"] == "malware"]))
    col3.metric("Ransomware", len(df[df["label"] == "ransomware"]))

    st.markdown("---")

    # ---------------- MAIN LAYOUT ----------------
    left, right = st.columns([2, 1])

    # ---------------- LIVE FEED ----------------
    with left:
        st.subheader("📰 Live Incident Feed")

        for _, row in df_feed.iterrows():
            st.markdown(
                f"""
                <div class="incident-card">
                    <div class="incident-title">{row['title']}</div>
                    <span class="badge {row['label']}">{row['label'].upper()}</span>
                    <span class="badge sev-{row['severity']}">{row['severity'].upper()}</span>
                    <span class="priority-pill">{row.get('priority','P3')}</span>
                    <div class="incident-summary">
                        {row['summary'][:180]}...
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # ---------------- ANALYTICS ----------------
    with right:
        st.subheader("📊 Threat Analytics")
        st.bar_chart(df["label"].value_counts())

        st.subheader("📈 Incident Trend")
        trend = df.dropna(subset=["collected_at"]).copy()
        trend["date"] = trend["collected_at"].dt.date
        st.line_chart(trend.groupby("date").size())

# ==================================================================
# INCIDENTS
# ==================================================================
elif menu == "Incidents":
    st.subheader("📰 All Incidents")
    st.dataframe(df[["title", "label", "severity", "summary"]])

# ==================================================================
# ANALYTICS
# ==================================================================
elif menu == "Analytics":
    st.subheader("📊 Threat Analytics")
    st.bar_chart(df["label"].value_counts())

# ==================================================================
# AI PREDICTION
# ==================================================================
if menu == "AI Prediction":
    st.markdown("## 🧠 AI Threat Prediction")

    st.markdown(
        "<div class='section'>Paste threat text below and let AI classify it.</div>",
        unsafe_allow_html=True,
    )

    user_input = st.text_area(
        "Threat / Incident Text",
        height=180,
        placeholder="Example: Fake banking email asking for OTP...",
    )

    if st.button("🔮 Predict"):
        if not user_input.strip():
            st.warning("⚠️ Please enter some text")
        else:
            label, confidence = predict_threat(user_input)

            if label == "unknown":
                st.warning(f"⚠️ Low confidence ({confidence:.2f}) – Unknown threat")
            else:
                st.success(f"✅ {label.upper()} ({confidence:.2f})")
                