import streamlit as st
import folium
from streamlit_folium import st_folium
import pandas as pd
import numpy as np
from math import radians, cos, sin, asin, sqrt
import io

# Page configuration
st.set_page_config(
    page_title="Apprentis d'Auteuil - Zones de Vie",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# CUSTOM CSS - APPRENTIS D'AUTEUIL BRANDING
# ============================================
st.markdown("""
<style>
    /* Import Inter font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    
    /* CSS Variables - Apprentis d'Auteuil palette */
    :root {
        --main: #db052b;
        --main-dark: #b51531;
        --white: #ffffff;
        --grey: #383838;
        --grey-light: #656565;
        --grey-10: #d8d8d8;
        --warm-01: #f5f6eb;
        --warm-02: #d4ccbe;
        --beige-01: #f5f6eb;
        --beige-02: #e1dbd0;
        --yellow-01: #fad663;
        --yellow-02: #d1ab47;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Main container - minimal padding */
    .main .block-container {
        padding-top: 0rem;
        padding-bottom: 0.3rem;
        max-width: 100%;
    }
    
    /* Compact header bar */
    .header-bar {
        background: var(--main);
        padding: 0.4rem 1rem;
        border-radius: 3px;
        margin-bottom: 0.4rem;
        display: flex;
        align-items: center;
        gap: 0.8rem;
    }
    
    .header-bar h1 {
        color: var(--white);
        margin: 0;
        font-family: 'Inter', sans-serif;
        font-size: 0.95rem;
        font-weight: 700;
        letter-spacing: -0.02em;
    }
    
    .header-bar .subtitle {
        color: rgba(255,255,255,0.85);
        font-size: 0.75rem;
        font-family: 'Inter', sans-serif;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: var(--warm-01);
        border-right: 1px solid var(--beige-02);
        min-width: 280px !important;
        max-width: 280px !important;
        width: 280px !important;
    }
    
    [data-testid="stSidebar"] > div:first-child {
        width: 280px !important;
    }
    
    [data-testid="stSidebar"] .block-container {
        padding-top: 0rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }
    
    /* Sidebar headers */
    [data-testid="stSidebar"] h3 {
        font-family: 'Inter', sans-serif;
        font-size: 0.8rem;
        font-weight: 700;
        color: var(--grey);
        margin-top: 0.3rem;
        margin-bottom: 0.4rem;
        padding-bottom: 0.3rem;
        border-bottom: 2px solid var(--main);
    }
    
    /* Age group filter with rectangle color */
    .age-filter-item {
        display: flex;
        align-items: center;
        padding: 0.3rem 0.5rem;
        margin: 0.2rem 0;
        border-radius: 3px;
        background: var(--white);
        border: 1px solid var(--beige-02);
        transition: all 0.2s ease;
    }
    
    .age-filter-item:hover {
        border-color: var(--main);
        box-shadow: 0 2px 4px rgba(219, 5, 43, 0.1);
    }
    
    .color-rect {
        width: 18px;
        height: 12px;
        border-radius: 2px;
        margin-right: 8px;
        flex-shrink: 0;
        border: 1px solid rgba(0,0,0,0.1);
    }
    
    /* Stats styling */
    .stat-box {
        background: var(--white);
        padding: 0.4rem;
        border-radius: 3px;
        text-align: center;
        border: 1px solid var(--beige-02);
    }
    
    .stat-box .number {
        font-family: 'Inter', sans-serif;
        font-size: 1.2rem;
        font-weight: 700;
        color: var(--main);
        line-height: 1;
    }
    
    .stat-box .label {
        font-size: 0.65rem;
        color: var(--grey-light);
        margin-top: 0.15rem;
    }
    
    /* Map container */
    .map-container {
        border-radius: 4px;
        overflow: hidden;
        box-shadow: 0 2px 6px rgba(0,0,0,0.08);
        border: 1px solid var(--beige-02);
        margin-top: 0.2rem;
    }
    
    /* Button styling */
    .stButton > button {
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        border-radius: 4px;
        transition: all 0.2s ease;
    }
    
    .stButton > button[kind="primary"] {
        background-color: var(--main);
        border-color: var(--main);
    }
    
    .stButton > button[kind="primary"]:hover {
        background-color: var(--main-dark);
        border-color: var(--main-dark);
    }
    
    /* Slider styling */
    .stSlider > div > div > div {
        background-color: var(--main);
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        font-size: 0.8rem;
        background-color: var(--white);
        border: 1px solid var(--beige-02);
        border-radius: 3px;
        padding: 0.4rem 0.6rem !important;
    }
    
    /* Remove extra spacing */
    .element-container {
        margin-bottom: 0.3rem;
    }
    
    /* Tighter markdown spacing */
    .stMarkdown p {
        margin-bottom: 0.3rem;
        font-size: 0.8rem;
    }
    
    .stMarkdown h3 {
        margin-top: 0.3rem;
        margin-bottom: 0.3rem;
    }
    
    /* Horizontal rule spacing */
    hr {
        margin: 0.4rem 0 !important;
    }
    
    /* File uploader */
    [data-testid="stFileUploader"] {
        padding: 0.5rem;
        background: var(--white);
        border-radius: 4px;
        border: 1px dashed var(--beige-02);
    }
    
    /* Metrics */
    [data-testid="stMetric"] {
        background: var(--white);
        padding: 0.35rem 0.4rem;
        border-radius: 3px;
        border: 1px solid var(--beige-02);
    }
    
    [data-testid="stMetric"] label {
        font-size: 0.65rem !important;
        font-family: 'Inter', sans-serif !important;
    }
    
    [data-testid="stMetric"] [data-testid="stMetricValue"] {
        font-size: 1.1rem !important;
        font-family: 'Inter', sans-serif !important;
        color: var(--main) !important;
        font-weight: 700 !important;
    }
    
    /* Checkbox styling */
    .stCheckbox label {
        font-family: 'Inter', sans-serif;
        font-size: 0.75rem;
    }
    
    /* Number input styling */
    [data-testid="stNumberInput"] input {
        font-size: 0.7rem !important;
        font-family: 'Inter', sans-serif !important;
        padding: 0.2rem 0.3rem !important;
    }
    
    [data-testid="stNumberInput"] label {
        font-size: 0.7rem !important;
    }
    
    /* Info/Help sections */
    .stAlert {
        border-radius: 4px;
        border: none;
        font-family: 'Inter', sans-serif;
    }
    
    /* Data editor */
    [data-testid="stDataFrame"] {
        border: 1px solid var(--beige-02);
        border-radius: 4px;
    }
    
    /* Hide ALL sidebar collapse/expand buttons */
    section[data-testid="stSidebar"] button[kind="header"],
    section[data-testid="stSidebar"] [data-testid="baseButton-header"],
    section[data-testid="stSidebar"] [data-testid="collapsedControl"],
    [data-testid="collapsedControl"] {
        display: none !important;
        visibility: hidden !important;
    }
    
    /* Ensure sidebar is always visible and locked */
    section[data-testid="stSidebar"] {
        display: block !important;
        pointer-events: auto !important;
    }
    
    section[data-testid="stSidebar"][aria-expanded="false"] {
        display: block !important;
        transform: none !important;
    }
    
    /* Custom metric with icon */
    .metric-with-icon {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.3rem;
        font-size: 1.1rem;
        font-weight: 700;
        color: var(--main);
    }
    
    .gold-star-icon {
        font-size: 1rem;
        color: #FF8C00;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# COMPACT HEADER
# ============================================
st.markdown("""
<div class="header-bar">
    <h1>🏠 Carte des Zones de Vie</h1>
    <span class="subtitle">Couverture géographique par tranche d'âge</span>
</div>
""", unsafe_allow_html=True)

# ============================================
# DATA LOADING WITH CACHING
# ============================================

# Age group configurations
age_group_priority = [
    "Très petits (0-6 ans)",
    "Petits (5-11 ans)",
    "Moyens (10-15 ans)",
    "Grands (14-18 ans)",
    "Jeunes Adultes (17-21 ans)",
    "Adultes (sup 21 ans)"
]

age_groups = {
    "Très petits (0-6 ans)": {
        "default": 1.0,
        "color": "#8B0000",
        "column": "Très petits (0-6 ans)",
        "short": "Très petits (0-6)"
    },
    "Petits (5-11 ans)": {
        "default": 10.0,
        "color": "#DC143C",
        "column": "Petits (5-11 ans)",
        "short": "Petits (5-11)"
    },
    "Moyens (10-15 ans)": {
        "default": 14.5,
        "color": "#FF4500",
        "column": "Moyens (10-15 ans)",
        "short": "Moyens (10-15)"
    },
    "Grands (14-18 ans)": {
        "default": 25.0,
        "color": "#FF6347",
        "column": "Grands (14-18 ans)",
        "short": "Grands (14-18)"
    },
    "Jeunes Adultes (17-21 ans)": {
        "default": 30.0,
        "color": "#FF69B4",
        "column": "Jeunes Adultes (17-21 ans)",
        "short": "Jeunes Ad. (17-21)"
    },
    "Adultes (sup 21 ans)": {
        "default": 30.0,
        "color": "#FDE0E0",
        "column": "Adultes (sup 21 ans)",
        "short": "Adultes (21+)"
    }
}

@st.cache_data
def load_default_data():
    """Load the default CSV file with caching"""
    try:
        df = pd.read_csv("Draft etablissements.csv", encoding='utf-8')
        df = df.dropna(subset=['lat', 'lng'])
        return df
    except Exception as e:
        st.error(f"Erreur de chargement du fichier par défaut: {e}")
        return pd.DataFrame(columns=['title', 'lat', 'lng'] + age_group_priority)

# Initialize session state for data persistence
if 'df' not in st.session_state:
    st.session_state.df = load_default_data()

# ============================================
# SIDEBAR
# ============================================

with st.sidebar:
    # CSV Upload
    st.markdown("### 📤 Import")
    uploaded_file = st.file_uploader(
        "CSV",
        type=['csv'],
        help="Colonnes: title, lat, lng + 6 groupes d'âge",
        label_visibility="collapsed"
    )
    
    if uploaded_file is not None:
        try:
            uploaded_df = pd.read_csv(uploaded_file, encoding='utf-8')
            required_columns = ['title', 'lat', 'lng'] + [ag for ag in age_group_priority]
            missing = [c for c in required_columns if c not in uploaded_df.columns]
            
            if missing:
                st.error(f"❌ {len(missing)} colonnes manquantes")
            elif not pd.api.types.is_numeric_dtype(uploaded_df['lat']):
                st.error("❌ lat/lng invalides")
            else:
                st.success(f"✅ {len(uploaded_df)} lignes")
                if st.button("Remplacer", type="primary", use_container_width=True):
                    uploaded_df = uploaded_df.dropna(subset=['lat', 'lng'])
                    st.session_state.df = uploaded_df
                    st.rerun()
        except Exception as e:
            st.error(f"❌ {e}")
    
    # Reset to default button
    if st.button("🔄 Réinitialiser", use_container_width=True):
        st.cache_data.clear()
        st.session_state.df = load_default_data()
        st.rerun()
    
    st.markdown("---")

# Get current data from session state
df = st.session_state.df

# Statistics
with st.sidebar:
    st.markdown("### 📊 Stats")
    
    # Total and complete coverage
    full_cov = sum(1 for _, r in df.iterrows() 
                   if sum(1 for ag in age_group_priority 
                          if str(r.get(ag, '')).upper() == 'TRUE') == 6)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            f'<div style="background:var(--white);padding:0.35rem 0.4rem;border-radius:3px;border:1px solid var(--beige-02);min-height:70px;display:flex;flex-direction:column;justify-content:space-between;">'
            f'<div style="font-size:0.65rem;font-family:Inter,sans-serif;color:#656565;line-height:1.2;">Total</div>'
            f'<div>'
            f'<span style="font-size:1.1rem;font-family:Inter,sans-serif;color:var(--main);font-weight:700;line-height:1;">{len(df)}</span>'
            f'</div>'
            f'</div>',
            unsafe_allow_html=True
        )
    
    with col2:
        st.markdown(
            f'<div style="background:var(--white);padding:0.35rem 0.4rem;border-radius:3px;border:1px solid var(--beige-02);min-height:70px;display:flex;flex-direction:column;justify-content:space-between;">'
            f'<div style="font-size:0.65rem;font-family:Inter,sans-serif;color:#656565;line-height:1.2;">Toutes les tranches d\'âge couvertes</div>'
            f'<div style="display:flex;align-items:center;justify-content:flex-start;gap:0.3rem;">'
            f'<svg width="16" height="20" viewBox="0 0 24 36" style="flex-shrink:0;">'
            f'<path d="M12 0C7.58 0 4 3.58 4 8c0 5.25 8 16 8 16s8-10.75 8-16c0-4.42-3.58-8-8-8z" fill="#FF8C00"/>'
            f'<circle cx="12" cy="8" r="3" fill="white"/>'
            f'<path d="M12 5l1 2h2l-1.5 1.5L14 11l-2-1-2 1 .5-2.5L9 7h2z" fill="#FF8C00"/>'
            f'</svg>'
            f'<span style="font-size:1.1rem;font-family:Inter,sans-serif;color:var(--main);font-weight:700;line-height:1;">{full_cov}</span>'
            f'</div>'
            f'</div>',
            unsafe_allow_html=True
        )
    
    # Count for each age group
    st.markdown("**Par tranche d'âge:**")
    for age_group in age_group_priority:
        col_name = age_groups[age_group]["column"]
        count = sum(1 for _, r in df.iterrows() 
                   if str(r.get(col_name, '')).strip().upper() == 'TRUE')
        color = age_groups[age_group]["color"]
        short = age_groups[age_group]["short"]
        
        st.markdown(
            f'<div style="display:flex;align-items:center;gap:8px;padding:2px 0;">'
            f'<div style="width:16px;height:10px;background:{color};border-radius:2px;border:1px solid rgba(0,0,0,0.1);"></div>'
            f'<span style="font-size:0.75rem;color:#656565;">{short}:</span>'
            f'<span style="font-size:0.75rem;font-weight:600;color:#383838;">{count}</span>'
            f'</div>',
            unsafe_allow_html=True
        )
    
    st.markdown("---")

# Age Group Toggles with Rectangle Colors
with st.sidebar:
    st.markdown("### 👁️ Filtres & Rayons")
    
    visible_age_groups = {}
    radius_values = {}
    
    for age_group in age_group_priority:
        config = age_groups[age_group]
        
        col1, col2, col3 = st.columns([1, 4, 3])
        
        with col1:
            st.markdown(
                f'<div class="color-rect" style="background:{config["color"]};margin-top:8px;"></div>',
                unsafe_allow_html=True
            )
        
        with col2:
            visible_age_groups[age_group] = st.checkbox(
                config["short"],
                value=True,
                key=f"vis_{age_group}",
                label_visibility="visible"
            )
        
        with col3:
            if visible_age_groups[age_group]:
                radius_values[age_group] = st.number_input(
                    "km",
                    min_value=0.5,
                    max_value=50.0,
                    value=config["default"],
                    step=0.5,
                    key=f"rad_{age_group}",
                    label_visibility="collapsed"
                )
            else:
                radius_values[age_group] = config["default"]

# ============================================
# HELPER FUNCTIONS
# ============================================
def haversine(lon1, lat1, lon2, lat2):
    lon1, lat1, lon2, lat2 = map(radians, [lon1, lat1, lon2, lat2])
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * asin(sqrt(a))
    return 6371 * c

# ============================================
# MAP CREATION
# ============================================
center_lat = 46.7
center_lng = 2.5

m = folium.Map(
    location=[center_lat, center_lng],
    zoom_start=6,
    tiles='CartoDB positron'
)

# Collect circles
all_circles = []

for idx, row in df.iterrows():
    title = row['title']
    lat = row['lat']
    lng = row['lng']
    
    for age_group in age_group_priority:
        if not visible_age_groups[age_group]:
            continue
            
        config = age_groups[age_group]
        column_name = config["column"]
        
        if column_name in df.columns:
            value = str(row[column_name]).strip().upper()
            if value == 'TRUE':
                radius_km = radius_values[age_group]
                
                all_circles.append({
                    'lat': lat,
                    'lng': lng,
                    'title': title,
                    'age_group': age_group,
                    'radius_km': radius_km,
                    'radius_meters': radius_km * 1000,
                    'color': config["color"],
                    'priority': age_group_priority.index(age_group)
                })

# Sort by priority (largest first)
all_circles.sort(key=lambda x: -x['priority'])

# Draw circles
for circle in all_circles:
    current_col = age_groups[circle['age_group']]["column"]
    estabs = []
    
    for _, row2 in df.iterrows():
        if current_col in df.columns:
            if str(row2[current_col]).strip().upper() == 'TRUE':
                dist = haversine(circle['lng'], circle['lat'], row2['lng'], row2['lat'])
                if dist <= circle['radius_km']:
                    estabs.append(row2['title'])
    
    popup_html = f"""
    <div style="font-family: Inter, -apple-system, sans-serif; min-width: 200px;">
        <div style="background: {circle['color']}; color: white; padding: 6px 10px; 
                    border-radius: 4px 4px 0 0; margin: -1px -1px 0 -1px; font-size: 12px;">
            <strong>{age_groups[circle['age_group']]['short']}</strong> · {circle['radius_km']} km
        </div>
        <div style="padding: 8px; background: #f5f6eb; border-radius: 0 0 4px 4px; font-size: 11px;">
            <div style="color: #656565; margin-bottom: 4px;">{len(estabs)} établissement(s)</div>
            <ul style="margin: 0; padding-left: 14px; color: #383838;">
    """
    
    for e in estabs[:6]:
        popup_html += f"<li>{e}</li>"
    if len(estabs) > 6:
        popup_html += f"<li style='color: #656565;'>+{len(estabs)-6} autres</li>"
    
    popup_html += "</ul></div></div>"
    
    folium.Circle(
        location=[circle['lat'], circle['lng']],
        radius=circle['radius_meters'],
        color=circle['color'],
        fill=True,
        fillColor=circle['color'],
        fillOpacity=0.6,
        opacity=0,
        weight=0,
        popup=folium.Popup(popup_html, max_width=280),
        tooltip=f"{age_groups[circle['age_group']]['short']} · {circle['radius_km']} km"
    ).add_to(m)

# Markers
for idx, row in df.iterrows():
    title = row['title']
    lat = row['lat']
    lng = row['lng']
    
    served = [ag for ag in age_group_priority 
              if str(row.get(age_groups[ag]["column"], '')).upper() == 'TRUE']
    
    popup = f"""
    <div style="font-family: Inter, sans-serif; min-width: 180px;">
        <div style="font-weight: 600; font-size: 13px; color: #383838; margin-bottom: 6px;">{title}</div>
        <div style="display: flex; flex-wrap: wrap; gap: 3px;">
    """
    
    for ag in served:
        c = age_groups[ag]["color"]
        popup += f'<span style="background:{c};color:white;padding:2px 6px;border-radius:3px;font-size:9px;">{age_groups[ag]["short"]}</span>'
    
    popup += "</div></div>"
    
    icon = folium.Icon(
        color='orange' if len(served) == 6 else 'gray',
        icon='star' if len(served) == 6 else 'circle',
        prefix='fa'
    )
    
    folium.Marker(
        location=[lat, lng],
        popup=folium.Popup(popup, max_width=280),
        tooltip=title,
        icon=icon
    ).add_to(m)

# ============================================
# MAIN CONTENT
# ============================================

# Map
st.markdown('<div class="map-container">', unsafe_allow_html=True)
st_folium(m, width=None, height=680, returned_objects=[])
st.markdown('</div>', unsafe_allow_html=True)

# Data section
st.markdown("---")

with st.expander("📋 Gérer les données", expanded=False):
    st.markdown("Double-cliquez pour modifier. Utilisez '+' pour ajouter.")
    
    edited_df = st.data_editor(
        df,
        num_rows="dynamic",
        use_container_width=True,
        column_config={
            "title": st.column_config.TextColumn("Établissement", required=True),
            "lat": st.column_config.NumberColumn("Lat", required=True, format="%.4f"),
            "lng": st.column_config.NumberColumn("Lng", required=True, format="%.4f"),
            "capacity": st.column_config.TextColumn("Cap."),
            **{ag: st.column_config.CheckboxColumn(age_groups[ag]["short"]) for ag in age_group_priority}
        }
    )
    
    if not edited_df.equals(df):
        c1, c2, c3 = st.columns([3, 1, 1])
        with c2:
            if st.button("💾 Appliquer", type="primary", use_container_width=True):
                st.session_state.df = edited_df
                st.rerun()
        with c3:
            if st.button("❌ Annuler", use_container_width=True):
                st.rerun()
    
    # Download button for current data
    st.markdown("---")
    csv_buffer = io.StringIO()
    df.to_csv(csv_buffer, index=False, encoding='utf-8')
    st.download_button(
        label="📥 Télécharger les données (CSV)",
        data=csv_buffer.getvalue(),
        file_name="etablissements_export.csv",
        mime="text/csv",
        use_container_width=True
    )

with st.expander("❓ Aide", expanded=False):
    st.markdown("""
    **Navigation** · Molette = zoom · Glisser = déplacer · Clic cercle = détails
    
    **Filtres** · Cochez/décochez les tranches d'âge · Modifiez les rayons (km)
    
    **Marqueurs** · ⭐ Orange = 6 tranches · ○ Gris = partiel
    
    **Données** · Téléchargez vos modifications avant de quitter.
    """)

