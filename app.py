import streamlit as st
import json
import os

# Page Config
st.set_page_config(
    page_title="Antigravity Skills Hub",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load Data
@st.cache_data
def load_skills():
    try:
        with open('skills.json', 'r', encoding='utf-8') as f:
            return json.load(f)['skills']
    except FileNotFoundError:
        st.error("skills.json not found. Please ensure it exists in the root directory.")
        return []

skills = load_skills()

# Styling
st.markdown("""
<style>
    .skill-card {
        background-color: #1E1E1E;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #333;
        margin-bottom: 20px;
        transition: transform 0.2s;
    }
    .skill-card:hover {
        border-color: #6366f1;
        transform: translateY(-2px);
    }
    .skill-title {
        color: #fff;
        font-size: 1.2rem;
        font-weight: bold;
        margin-bottom: 10px;
    }
    .skill-desc {
        color: #aaa;
        font-size: 0.9rem;
        margin-bottom: 15px;
        line-height: 1.5;
    }
    .tag {
        display: inline-block;
        padding: 3px 10px;
        border-radius: 15px;
        background-color: #333;
        color: #ddd;
        font-size: 0.75rem;
        margin-right: 5px;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("⚡ Antigravity")
st.sidebar.markdown("---")

# Search & Filter
search_query = st.sidebar.text_input("🔍 Search Skills", placeholder="e.g., 'pdf', 'optimize'...")

categories = sorted(list(set(s['category'] for s in skills)))
selected_category = st.sidebar.radio("📁 Categories", ["All Skills"] + [c.title() for c in categories])

st.sidebar.markdown("---")
st.sidebar.success(f"System Operational\n\n**{len(skills)} Skills Loaded**")

# Filtering Logic
filtered_skills = skills

if selected_category != "All Skills":
    filtered_skills = [s for s in filtered_skills if s['category'].lower() == selected_category.lower()]

if search_query:
    filtered_skills = [s for s in filtered_skills if 
                       search_query.lower() in s['name'].lower() or 
                       search_query.lower() in s['description'].lower()]

# Main Content
st.title("Master Your Intelligence")
st.markdown(f"**{len(filtered_skills)}** skills found matching your criteria.")

# Grid Layout
cols = st.columns(3)

for idx, skill in enumerate(filtered_skills):
    with cols[idx % 3]:
        with st.container():
            st.markdown(f"""
            <div class="skill-card">
                <div class="skill-title">{skill['name']}</div>
                <div style="margin-bottom: 10px;">
                    <span class="tag">{skill['category']}</span>
                </div>
                <div class="skill-desc">{skill['description'][:120]}...</div>
            </div>
            """, unsafe_allow_html=True)
            
            with st.expander("Use this Skill"):
                st.markdown(f"**Path**: `{skill['path']}`")
                st.code(skill['usage'], language="text")
