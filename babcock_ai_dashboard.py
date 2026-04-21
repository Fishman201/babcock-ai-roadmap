import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import json

# --- CONFIGURATION & STYLING ---
st.set_page_config(page_title="Babcock AI Portfolio Portal", layout="wide", page_icon="🚀")

# --- FRAMEWORK DESCRIPTORS ---
VALUE_DESCRIPTORS = {
    "1: Unclear or Marginal Value < £100k": 1,
    "2: Low but tangible value (£100k – 250k)": 2,
    "3: Moderate, business-meaningful value (£250k – 500K)": 3,
    "4: High Value, Clear Financial Impact (£500k – £1M)": 4,
    "5: Very high value (> £1M)": 5
}

FEASIBILITY_DESCRIPTORS = {
    "1: Not currently feasible": 1,
    "2: Major Challenges; Success uncertain": 2,
    "3: Feasible with known challenges": 3,
    "4: Highly feasible with manageable complexity": 4,
    "5: Straightforward to deliver with current capability": 5
}

DATA_DESCRIPTORS = {
    "1: Data unavailable or unknown": 1,
    "2: Data exists but poor quality/ownership unclear": 2,
    "3: Data available but needs cleansing or integration": 3,
    "4: Data largely ready; minor preparation needed": 4,
    "5: Data fully available, clean, and approved": 5
}

RISK_DESCRIPTORS = {
    "1: High residual risk; likely policy, legal, or safety issues": 1,
    "2: Material risk requiring strong mitigation": 2,
    "3: Moderate, manageable risk": 3,
    "4: Low risk with standard controls": 4,
    "5: Minimal risk; well within policy and assurance norms": 5
}

TTV_DESCRIPTORS = {
    "5: Immediate (< 3 months)": 5,
    "4: 3-6 months": 4,
    "3: 6-12 months": 3,
    "2: 12-18 months": 2,
    "1: Long term (> 18 months or > 3 months slow)": 1
}

STRATEGIC_DESCRIPTORS = {
    "1: Low Alignment": 1,
    "2: Partial Alignment with BU Goals": 2,
    "3: Supports Sector Key Priorities": 3,
    "4: Strong Strategic Fit": 4,
    "5: Core Global Strategic Objective": 5
}

# CUSTOM CSS for Glassmorphism & Branding
st.markdown("""
    <style>
    .main {
        background: radial-gradient(circle at top right, #002f6c, #001f4d);
    }
    .stApp {
        background-color: transparent;
    }
    .main .block-container {
        padding-top: 3.5rem !important;
        padding-bottom: 3rem !important;
    }
    .glass-card {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(12px);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 20px;
        transition: transform 0.3s ease;
        height: 100%;
        min-height: 240px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }
    .glass-card:hover {
        transform: translateY(-5px);
        background: rgba(255, 255, 255, 0.08);
    }
    .card-title {
        color: #f0f4f8;
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 8px;
        overflow-wrap: break-word;
        word-wrap: break-word;
        hyphens: auto;
        line-height: 1.2;
    }
    .card-score {
        font-size: 2rem;
        font-weight: 700;
        margin: 10px 0;
    }
    .matrix-label {
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        padding: 2px 8px;
        border-radius: 4px;
        background: rgba(255, 255, 255, 0.1);
        margin-bottom: 8px;
        display: inline-block;
    }
    .metric-card {
        text-align: center;
        padding: 15px;
        border-radius: 12px;
        background: rgba(255, 255, 255, 0.1);
    }
    h1, h2, h3 {
        color: #f0f4f8 !important;
    }
    .stButton>button {
        background-color: #002f6c !important;
        color: white !important;
        border-radius: 8px !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
    }
    .stExpander {
        background: rgba(255, 255, 255, 0.03) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 8px !important;
        margin-bottom: 15px;
    }
    /* Slider Legibility Fixes */
    .stSlider label, .stSelectSlider label, .stSelectbox label {
        color: #ffffff !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
    }
    div[data-testid="stThumbValue"] {
        color: #ffffff !important;
        background-color: #002f6c !important;
        font-weight: bold !important;
        border: 1px solid #70f0ff !important;
        padding: 2px 6px !important;
        border-radius: 4px !important;
    }
    div[data-baseweb="slider"] [role="slider"] {
        background-color: #00d4ff !important;
        border: 2px solid white !important;
    }
    /* HIDE SLIDER SCALE LABELS to prevent overlap but ENSURE TEXT COLOUR is bright */
    div[data-testid="stSlider"] [data-baseweb="slider"] + div,
    div[data-testid="stSelectSlider"] [data-baseweb="slider"] + div {
        display: none !important;
        color: #ffffff !important;
    }
    div[data-baseweb="slider"] div {
        color: #ffffff !important;
    }
    div[data-baseweb="slider"] {
        margin-top: 15px;
        margin-bottom: 10px;
    }
    /* Strategic Matrix Styles */
    .matrix-grid {
        display: grid;
        grid-template-columns: 180px 1fr 1fr 1fr;
        gap: 15px;
        align-items: stretch;
        margin-top: 20px;
    }
    .matrix-col-header, .matrix-row-header {
        display: flex;
        align-items: center;
        justify-content: center;
        text-align: center;
        padding: 15px;
        font-weight: 600;
        color: #aaa;
        font-size: 0.9rem;
        background: rgba(255, 255, 255, 0.05);
        border-radius: 8px;
        border: 1px dashed rgba(255, 255, 255, 0.2);
    }
    .matrix-card {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 20px;
        text-align: center;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        gap: 10px;
        transition: all 0.3s ease;
    }
    .matrix-card:hover {
        background: rgba(255, 255, 255, 0.08);
        transform: translateY(-2px);
    }
    .matrix-card h4 {
        margin: 0;
        font-size: 1.1rem;
        color: #fff;
    }
    .matrix-card p {
        margin: 0;
        font-size: 0.8rem;
        color: #aaa;
        line-height: 1.3;
    }
    .matrix-count {
        font-size: 0.8rem;
        font-weight: 700;
        padding: 2px 8px;
        border-radius: 20px;
        background: rgba(255, 255, 255, 0.2);
        color: #fff;
        margin-top: 5px;
    }
    .cell-tier1 { border-top: 3px solid #00d4ff; }
    .cell-tier2 { border-top: 3px solid #70f0ff; }
    .cell-tier3 { border-top: 3px solid #ffd700; }
    .cell-danger { border-top: 3px solid #ff4b4b; }
    </style>
""", unsafe_allow_html=True)

# --- MATRIX LOGIC ---
def get_matrix_category(value, feasibility):
    """
    Returns the prioritization category based on the 3x3 Value/Feasibility matrix.
    """
    v = value
    f = feasibility
    
    if v >= 4: # High Value
        if f >= 4: return "⭐ Quick Win"
        if f == 3: return "🚀 Strategic Bet"
        return "⚠️ Major Project"
    elif v == 3: # Med Value
        if f >= 4: return "🍎 Low-Hanging Fruit"
        if f == 3: return "💼 Core Portfolio"
        return "⚖️ Evaluate"
    else: # Low Value
        if f >= 4: return "🩹 Fill-in"
        if f == 3: return "⏸️ Distraction"
    return "⛔ Time Sink"

# --- STRATEGIC MATRIX METADATA ---
MATRIX_METADATA = [
    # Row 1: High Value
    [
        {"id": "major", "title": "⚠️ Major Projects", "desc": "Plan carefully; high risk/reward", "tier": "tier3", "cat": "⚠️ Major Project"},
        {"id": "bets", "title": "🚀 Strategic Bets", "desc": "High impact, moderate effort", "tier": "tier2", "cat": "🚀 Strategic Bet"},
        {"id": "wins", "title": "⭐ Quick Wins", "desc": "Top priority; immediate ROI", "tier": "tier1", "cat": "⭐ Quick Win"}
    ],
    # Row 2: Medium Value
    [
        {"id": "eval", "title": "⚖️ Evaluate", "desc": "Requires strong justification", "tier": "tier2", "cat": "⚖️ Evaluate"},
        {"id": "core", "title": "💼 Core Portfolio", "desc": "Standard continuous improvement", "tier": "tier1", "cat": "💼 Core Portfolio"},
        {"id": "fruit", "title": "🍎 Low-Hanging Fruit", "desc": "Execute if capacity allows", "tier": "tier1", "cat": "🍎 Low-Hanging Fruit"}
    ],
    # Row 3: Low Value
    [
        {"id": "sinks", "title": "⛔ Time Sinks", "desc": "Discard or reject", "tier": "danger", "cat": "⛔ Time Sink"},
        {"id": "distract", "title": "⏸️ Distractions", "desc": "Deprioritize", "tier": "tier3", "cat": "⏸️ Distraction"},
        {"id": "fill", "title": "🩹 Fill-ins", "desc": "Minor quality-of-life updates", "tier": "tier2", "cat": "🩹 Fill-in"}
    ]
]
ROW_LABELS = ['High Value (4-5)', 'Medium Value (3)', 'Low Value (1-2)']
COL_LABELS = ['Low Feasibility (1-2)', 'Medium Feasibility (3)', 'High Feasibility (4-5)']

def render_strategy_matrix(df):
    """Renders the high-fidelity 3x3 strategic matrix grid."""
    html = '<div class="matrix-grid">'
    html += '<div class="matrix-corner"></div>'
    for col in COL_LABELS:
        html += f'<div class="matrix-col-header">{col}</div>'
    
    for row_idx, row_label in enumerate(ROW_LABELS):
        html += f'<div class="matrix-row-header">{row_label}</div>'
        for cell in MATRIX_METADATA[row_idx]:
            count = len(df[df['matrix_cat'] == cell['cat']])
            html += f'<div class="matrix-card cell-{cell["tier"]}">'
            html += f'<h4>{cell["title"]}</h4>'
            html += f'<p>{cell["desc"]}</p>'
            html += f'<div class="matrix-count">{count} Initiative(s)</div>'
            html += '</div>'
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)

# --- SCORING LOGIC ---
def calculate_prioritization_score(data):
    weights = {'value': 0.30, 'feasibility': 0.20, 'data_readiness': 0.15, 'risk': 0.15, 'ttv_score': 0.10, 'strategic_score': 0.10}
    def get_val(key, mapping):
        if isinstance(key, (int, float)): return key
        return mapping.get(key, 1)
    s_val = get_val(data.get('value'), VALUE_DESCRIPTORS)
    s_feas = get_val(data.get('feasibility'), FEASIBILITY_DESCRIPTORS)
    s_data = get_val(data.get('data_readiness'), DATA_DESCRIPTORS)
    s_risk = get_val(data.get('risk_score'), RISK_DESCRIPTORS)
    s_ttv = get_val(data.get('ttv_score'), TTV_DESCRIPTORS)
    s_strat = get_val(data.get('strategic_score'), STRATEGIC_DESCRIPTORS)
    score = (s_val * 20 * weights['value'] + s_feas * 20 * weights['feasibility'] + s_data * 20 * weights['data_readiness'] + s_risk * 20 * weights['risk'] + s_ttv * 20 * weights['ttv_score'] + s_strat * 20 * weights['strategic_score'])
    return round(score, 1)

# --- SESSION STATE INITIALIZATION ---
if 'submissions' not in st.session_state:
    st.session_state.submissions = []
if 'view_id' not in st.session_state:
    st.session_state.view_id = None

def load_sample_data():
    sample_cases = [
        {"id": 1, "title": "Predictive Ship Maintenance", "sector": "Marine", "bu": "Naval Ships", "quarter": "Q2 2026", "value": 5, "feasibility": 4, "data_readiness": 4, "risk_score": 4, "ttv_score": 3, "strategic_score": 5, "cost": "£250k-500k", "status": "In Review", "stop_rule": False},
        {"id": 2, "title": "Nuclear Safety Log Analyzer", "sector": "Nuclear", "bu": "Submarines", "quarter": "Q2 2026", "value": 4, "feasibility": 3, "data_readiness": 5, "risk_score": 2, "ttv_score": 4, "strategic_score": 4, "cost": "£100k-250k", "status": "Technical Triage", "stop_rule": False},
        {"id": 3, "title": "Aviation Route Optimization", "sector": "Aviation", "bu": "Aviation Ops", "quarter": "Q3 2026", "value": 5, "feasibility": 5, "data_readiness": 4, "risk_score": 5, "ttv_score": 5, "strategic_score": 4, "cost": "< £100k", "status": "Approved", "stop_rule": False},
        {"id": 4, "title": "HR Talent Matching", "sector": "Mission Systems", "bu": "Corporate", "quarter": "Q2 2026", "value": 2, "feasibility": 5, "data_readiness": 5, "risk_score": 5, "ttv_score": 5, "strategic_score": 3, "cost": "< £100k", "status": "In Review", "stop_rule": False},
        {"id": 5, "title": "Supply Chain Risk Pulse", "sector": "Land", "bu": "DSG", "quarter": "Q4 2026", "value": 4, "feasibility": 4, "data_readiness": 3, "risk_score": 3, "ttv_score": 2, "strategic_score": 5, "cost": "> £500k", "status": "In Review", "stop_rule": False}
    ]
    for case in sample_cases:
        case['total_score'] = calculate_prioritization_score(case)
        case['matrix_cat'] = get_matrix_category(case['value'], case['feasibility'])
    st.session_state.submissions = sample_cases

# --- UI COMPONENTS ---
def render_sidebar():
    with st.sidebar:
        st.image("https://www.babcockinternational.com/wp-content/themes/babcock-theme/assets/images/logo.svg", width=150)
        st.markdown("### AI Portfolio Controls")
        page = st.radio("Navigation", ["Dashboard & Roadmap", "Submit New Use Case", "Detailed Portfolio"])
        st.divider()
        if st.button("🔄 Reset & Load Sample Data"):
            load_sample_data()
            st.rerun()
        st.info("Babcock Global AI Governance | AIDEX v2.5")
        
        with st.expander("📊 Strategic Label Guide"):
            st.markdown("""
            **High Value (4-5)**
            - ⭐ **Quick Win**: Top priority; immediate ROI.
            - 🚀 **Strategic Bet**: High impact, moderate effort.
            - ⚠️ **Major Project**: Plan carefully; high risk/reward.

            **Medium Value (3)**
            - 🍎 **Low-Hanging Fruit**: Execute if capacity allows.
            - 💼 **Core Portfolio**: Continuous improvement.
            - ⚖️ **Evaluate**: Requires strong justification.

            **Low Value (1-2)**
            - 🩹 **Fill-in**: Minor quality-of-life updates.
            - ⏸️ **Distraction**: Deprioritize.
            - ⛔ **Time Sink**: Discard or reject.
            """)
    return page

def render_intake_report(data):
    """Renders a professional, read-only summary of the 47-point framework submission."""
    st.button("⬅️ Back to Roadmap", on_click=lambda: st.session_state.update({"view_id": None}))
    
    col1, col2 = st.columns([3, 1])
    with col1:
        st.title(f"📄 Intake Report: {data['title']}")
        st.caption(f"ID: {data['id']} | Sector: {data['sector']} | Status: {data['status']}")
    with col2:
        # Generate exhaustive Markdown for "Open as File"
        md_content = f"""# AI Intake Form: {data['title']}
## Sector: {data['sector']} | BU: {data.get('bu', 'N/A')} | Quarter: {data.get('quarter', 'TBD')}

### ⚖️ Strategic Priority: {data.get('matrix_cat', 'N/A')}
**Total Governance Score: {data['total_score']}/100**

---
### Section 1 & 2: Identification & Basic Info
- **Business Unit:** {data.get('bu', 'N/A')}
- **Function:** {data.get('function', 'N/A')}
- **Primary Contact:** {data.get('contact', 'N/A')}
- **AI Category:** {data.get('ai_cat', 'N/A')}
- **Urgency:** {data.get('urgency', 'Normal')}
- **Brief Description:** {data.get('description', 'N/A')}
- **Justification for AI:** {data.get('justification', 'N/A')}

---
### Section 3: Governance & Mandatory Roles
- **Business Owner:** {data.get('b_owner', 'N/A')}
- **Technical Owner:** {data.get('t_owner', 'N/A')}
- **Risk Owner:** {data.get('r_owner', 'N/A')}
- **Data Owner:** {data.get('d_owner', 'N/A')}
- **Funding Status:** {data.get('funding', 'N/A')}

---
### Section 4: Data Sources & Privacy
- **Data Requirements:** {data.get('d_reqs', 'N/A')}
- **Data Cleansing Required:** {data.get('cleansing', 'N/A')}
- **Personal/Sensitive Data:** {data.get('sensitive_data', 'N/A')}
- **DPIA Status:** {data.get('dpia', 'N/A')}
- **Export Control Gate:** {data.get('export_control', 'N/A')}

---
### Section 5: Autonomy & Agentic Assessment
- **Level of Autonomy:** {data.get('autonomy_level', 'N/A')}
- **System Permissions:** {", ".join(data.get('permissions', [])) if data.get('permissions') else 'None'}
- **Persistent State:** {data.get('persistent', 'N/A')}
- **Human-in-the-Loop:** {data.get('hitl', 'N/A')}

---
### Section 7: Compliance & Risk
- **Safety Criticality:** {data.get('safety_crit', 'N/A')}
- **Workforce Impact:** {data.get('workforce', 'N/A')}
- **Stop Rule Flagged:** {data.get('stop_rule', 'N/A')}
- **Foreseeable Risks:** {data.get('risks', 'N/A')}

---
### Section 9: Steering & Scoring
- **Value Score:** {data.get('value')}
- **Feasibility:** {data.get('feasibility')}
- **Data Readiness:** {data.get('data_readiness')}
- **Risk Score:** {data.get('risk_score')}
- **Time-to-Value:** {data.get('ttv_score')}
- **Strategic Alignment:** {data.get('strategic_score')}
- **Cost ROM:** {data.get('cost', 'N/A')}

*Generated by Babcock AI Portfolio Portal - {datetime.now().strftime('%Y-%m-%d')}*
"""
        st.download_button("💾 Download as File (.md)", md_content, file_name=f"Intake_{data['id']}.md")

    st.divider()
    
    # RENDER ALL SECTIONS 1-9
    with st.expander("Section 1-3: Identity, Justification & Roles", expanded=True):
        c1, c2 = st.columns(2)
        with c1:
            st.markdown(f"**Business Unit:** {data.get('bu', 'N/A')}")
            st.markdown(f"**Function:** {data.get('function', 'N/A')}")
            st.markdown(f"**AI Category:** {data.get('ai_cat', 'N/A')}")
            st.markdown(f"**Urgency:** {data.get('urgency', 'Normal')}")
        with c2:
            st.markdown(f"**Business Owner:** {data.get('b_owner', 'N/A')}")
            st.markdown(f"**Technical Owner:** {data.get('t_owner', 'N/A')}")
            st.markdown(f"**Funding Status:** {data.get('funding', 'N/A')}")
        st.markdown(f"**Brief Description:** {data.get('description', 'N/A')}")
        st.markdown(f"**Justification:** {data.get('justification', 'N/A')}")
    
    with st.expander("Section 4-5: Data, Privacy & Autonomy", expanded=True):
        c1, c2 = st.columns(2)
        with c1:
            st.write(f"**Data Requirements:** {data.get('d_reqs', 'N/A')}")
            st.write(f"**Personal/Sensitive Data:** {data.get('sensitive_data', 'N/A')}")
            st.write(f"**DPIA Status:** {data.get('dpia', 'N/A')}")
        with c2:
            st.write(f"**Autonomy Level:** {data.get('autonomy_level', 'N/A')}")
            st.write(f"**Persistent State:** {data.get('persistent', 'N/A')}")
            st.write(f"**Export Control Gate:** {data.get('export_control', 'N/A')}")
        st.write(f"**System Permissions:** {', '.join(data.get('permissions', [])) if data.get('permissions') else 'None'}")
    
    with st.expander("Section 7-9: Risk Profile & Steering", expanded=True):
        c1, c2 = st.columns(2)
        with c1:
            st.info(f"**Stop Rule Flagged:** {'Yes ⚠️' if data.get('stop_rule') else 'No ✅'}")
            st.write(f"**Workforce Impact:** {data.get('workforce', 'N/A')}")
            st.write(f"**Safety Criticality:** {data.get('safety_crit', 'N/A')}")
        with c2:
            st.metric("Governance Score", data['total_score'])
            st.metric("Matrix Category", data['matrix_cat'])
        st.write(f"**Foreseeable Risks:** {data.get('risks', 'N/A')}")

def page_dashboard():
    if st.session_state.view_id:
        selected_case = next((s for s in st.session_state.submissions if s['id'] == st.session_state.view_id), None)
        if selected_case:
            render_intake_report(selected_case)
            return

    st.title("🛡️ Babcock AI Strategic Roadmap")
    if not st.session_state.submissions:
        st.warning("No data found. Please submit a use case or load sample data in the sidebar.")
        return
    df = pd.DataFrame(st.session_state.submissions)
    
    # KEY METRICS
    m1, m2, m3, m4 = st.columns(4)
    with m1: st.metric("Total Submissions", len(df))
    with m2: st.metric("Engaged Sectors", df['sector'].nunique())
    with m3: st.metric("High Value (>80)", len(df[df['total_score'] >= 80]))
    with m4: st.metric("Flagged/Stop Rule", len(df[df.get('stop_rule', False) == True]))

    st.divider()
    
    tab_matrix, tab_bubble = st.tabs(["📊 Strategic Overview Matrix", "📈 Comparison Bubble Chart"])
    
    with tab_matrix:
        st.subheader("Babcock Strategic Prioritization Matrix")
        render_strategy_matrix(df)
        
    with tab_bubble:
        st.subheader("Comparison Matrix: Value vs. Feasibility")
        fig = px.scatter(df, x="feasibility", y="value", size="total_score", color="sector", hover_name="title", 
                         size_max=40, labels={"feasibility": "Technical Feasibility (1-5)", "value": "Business Value (1-5)"}, 
                         template="plotly_dark",
                         hover_data={"matrix_cat": True, "total_score": True, "sector": False, "value": False, "feasibility": False})
        
        # Adding Matrix Quadrant annotations/shapes
        fig.add_vrect(x0=3.5, x1=5.5, fillcolor="green", opacity=0.05, layer="below", line_width=0)
        fig.add_hrect(y0=3.5, y1=5.5, fillcolor="green", opacity=0.05, layer="below", line_width=0)
        
        fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)

    st.divider()
    quarters = sorted(df['quarter'].unique())
    tabs = st.tabs([f"📅 {q}" for q in quarters])
    for i, q in enumerate(quarters):
        with tabs[i]:
            st.subheader(f"Top 5 Ranked Initiatives for {q}")
            q_df = df[df['quarter'] == q].sort_values(by='total_score', ascending=False).head(5)
            if not q_df.empty:
                # Use Streamlit columns for interactivity
                cols = st.columns(len(q_df))
                for idx, (idx_df, row) in enumerate(q_df.iterrows()):
                    with cols[idx]:
                        color = "#ff4b4b" if row.get('stop_rule') else "#00d4ff"
                        st.markdown(f"""
                            <div class="glass-card" style="border-top: 4px solid {color}; padding: 15px; min-height: 200px;">
                                <div class="matrix-label">{row['matrix_cat']}</div>
                                <div class="card-title" style="font-size: 1rem;">{row['title']}</div>
                                <div class="card-score" style="color: {color}; font-size: 1.5rem; margin: 5px 0;">{row['total_score']}</div>
                                <div style="font-size: 0.8rem; opacity: 0.7;">{row['sector']} | {row['cost']}</div>
                            </div>
                        """, unsafe_allow_html=True)
                        if st.button(f"📋 View Form", key=f"btn_{row['id']}"):
                            st.session_state.view_id = row['id']
                            st.rerun()
            else:
                st.write("No initiatives scheduled for this quarter.")

def page_submit():
    st.title("📝 Full Framework AI Submission")
    st.markdown("Digitized 47-point **Babcock Global AI Use Case Submission Framework**.")
    with st.form("full_framework_form"):
        with st.expander("Section 1 & 2: Identification & Basic Info", expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                title = st.text_input("1. AI Use Case Title*", placeholder="e.g. Predictive Fleet Maintenance")
                sector = st.selectbox("2. Sector*", ["Aviation", "Land", "Marine", "Mission Systems", "Nuclear", "Shared Services"])
                bu = st.text_input("3. Business Unit*")
                function = st.text_input("4. Function (e.g. IT, Engineering)")
            with col2:
                contact = st.text_input("5. Primary Contact (Name, Title, Email)")
                ai_cat = st.selectbox("6. AI Category", ["Descriptive AI", "Generative AI", "Predictive AI", "NLP", "Computer Vision", "Agentic Systems"])
                urgency = st.radio("7. Urgency", ["Normal", "High", "Critical"])
            description = st.text_area("8. Brief description (Problem + Solution + Outcome)")
            justification = st.text_area("9. Justification for Using AI (Value over Non-AI)")
        with st.expander("Section 3: Governance & Mandatory Roles"):
            col1, col2 = st.columns(2)
            with col1:
                b_owner = st.text_input("10. Business Owner"); t_owner = st.text_input("11. Technical Owner")
            with col2:
                r_owner = st.text_input("12. Risk Owner"); d_owner = st.text_input("13. Data Owner")
            funding = st.selectbox("14. Funding Status", ["Secured", "Budgeted", "Unsecured", "External"])
        with st.expander("Section 4: Data Sources, Privacy & Security"):
            d_reqs = st.text_area("15. Data Requirements (Source, Availability)")
            col1, col2 = st.columns(2)
            with col1:
                sensitive_data = st.checkbox("16. Personal or Sensitive Data involved?"); dpia = st.checkbox("17. DPIA completed or requested?")
            with col2:
                export_control = st.checkbox("18. Export Controls Gate (Defence/Dual-use)?"); cleansing = st.checkbox("19. Data cleansing required?")
        with st.expander("Section 5: Autonomy & Agentic Assessment"):
            autonomy_level = st.select_slider("20. Level of Autonomy", options=["Recommendation Only", "Human-in-the-loop", "Decision Support", "Full Autonomy"])
            permissions = st.multiselect("21. System Permissions", ["Read records", "Write/Modify", "Delete records", "Trigger workflows", "External API access"])
            col1, col2 = st.columns(2)
            with col1: persistent = st.checkbox("22. Persistent State (Memory)?")
            with col2: hitl = st.checkbox("23. Human-in-the-Loop required?")
        with st.expander("Section 7: Compliance, Risk & Prohibited Use"):
            col1, col2 = st.columns(2)
            with col1: safety_crit = st.checkbox("24. Domain/Safety Criticality?"); workforce = st.checkbox("25. Workforce Impact (Recruitment/Profiling)?")
            with col2: stop_rule = st.checkbox("26. Stop Rule Check (Flag Prohibited Use)?")
            risks = st.text_area("27. Foreseeable Risks (Technical, Ethical, Legal)")
            if stop_rule: st.warning("⚠️ STOP RULE FLAGGED: This submission indicates potential prohibited use. AIDEX Triage required immediately.")
        with st.expander("Section 9: Committee Steering (Scoring)", expanded=True):
            value_in = st.select_slider("28. Value Score (Financial/Impact)", options=list(VALUE_DESCRIPTORS.keys()), value=list(VALUE_DESCRIPTORS.keys())[2])
            feas_in = st.select_slider("29. Feasibility (Tech & Org)", options=list(FEASIBILITY_DESCRIPTORS.keys()), value=list(FEASIBILITY_DESCRIPTORS.keys())[2])
            data_in = st.select_slider("30. Data Readiness", options=list(DATA_DESCRIPTORS.keys()), value=list(DATA_DESCRIPTORS.keys())[2])
            risk_in = st.select_slider("31. Risk Score (Higher = Safer)", options=list(RISK_DESCRIPTORS.keys()), value=list(RISK_DESCRIPTORS.keys())[4])
            ttv_in = st.select_slider("32. Time-to-Value (Speed)", options=list(TTV_DESCRIPTORS.keys()), value=list(TTV_DESCRIPTORS.keys())[2])
            strat_in = st.select_slider("33. Strategic Priority", options=list(STRATEGIC_DESCRIPTORS.keys()), value=list(STRATEGIC_DESCRIPTORS.keys())[2])
            
            col1, col2 = st.columns(2)
            with col1:
                quarter = st.selectbox("34. Recommended Quarter", ["Q2 2026", "Q3 2026", "Q4 2026", "Q1 2027"])
            with col2:
                cost = st.selectbox("35. Cost ROM", ["< £100k", "£100k-500k", "> £500k"])
        submitted = st.form_submit_button("Submit Assessment", type="primary")
        if submitted:
            if not title or not bu: st.error("Please fill in mandatory fields (Title and Business Unit).")
            else:
                v_pts = VALUE_DESCRIPTORS[value_in]; f_pts = FEASIBILITY_DESCRIPTORS[feas_in]
                new_data = {
                    "id": len(st.session_state.submissions) + 1,
                    "title": title, "sector": sector, "bu": bu, "function": function, "contact": contact,
                    "ai_cat": ai_cat, "urgency": urgency, "description": description, "justification": justification,
                    "b_owner": b_owner, "t_owner": t_owner, "r_owner": r_owner, "d_owner": d_owner, "funding": funding,
                    "d_reqs": d_reqs, "cleansing": cleansing, "sensitive_data": sensitive_data, "dpia": dpia, "export_control": export_control,
                    "autonomy_level": autonomy_level, "permissions": permissions, "persistent": persistent, "hitl": hitl,
                    "safety_crit": safety_crit, "workforce": workforce, "risks": risks, "stop_rule": stop_rule,
                    "quarter": quarter, "cost": cost,
                    "value": v_pts, "feasibility": f_pts, "data_readiness": DATA_DESCRIPTORS[data_in], 
                    "risk_score": RISK_DESCRIPTORS[risk_in], "ttv_score": TTV_DESCRIPTORS[ttv_in], 
                    "strategic_score": STRATEGIC_DESCRIPTORS[strat_in],
                    "status": "Awaiting Review" if not stop_rule else "FLAGGED",
                    "matrix_cat": get_matrix_category(v_pts, f_pts)
                }
                new_data['total_score'] = calculate_prioritization_score(new_data)
                st.session_state.submissions.append(new_data)
                st.success(f"Assessment Submitted! Score: {new_data['total_score']}"); st.balloons()

def page_portfolio():
    st.title("🗂️ Detailed Portfolio Analysis")
    if not st.session_state.submissions:
        st.warning("No data found.")
        return
    df = pd.DataFrame(st.session_state.submissions)
    st.subheader("Global AI Pipeline")
    col1, col2, col3 = st.columns(3)
    with col1: f_sector = st.multiselect("Filter Sector", df['sector'].unique(), default=df['sector'].unique())
    with col2: f_status = st.multiselect("Filter Status", df['status'].unique(), default=df['status'].unique())
    with col3: f_quarter = st.multiselect("Filter Quarter", df['quarter'].unique(), default=df['quarter'].unique())
    filtered_df = df[df['sector'].isin(f_sector) & df['status'].isin(f_status) & df['quarter'].isin(f_quarter)]
    st.dataframe(filtered_df[['title', 'sector', 'bu', 'quarter', 'matrix_cat', 'total_score', 'status', 'cost', 'stop_rule']], use_container_width=True)
    st.divider()
    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button("Export Detailed Pipeline (CSV)", csv, "babcock_ai_pipeline.csv", "text/csv")

def main():
    selected_page = render_sidebar()
    if selected_page == "Dashboard & Roadmap": page_dashboard()
    elif selected_page == "Submit New Use Case": page_submit()
    elif selected_page == "Detailed Portfolio": page_portfolio()

if __name__ == "__main__":
    main()
