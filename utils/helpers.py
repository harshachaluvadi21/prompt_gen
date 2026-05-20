import streamlit as st

def inject_premium_styles():
    """
    Injects custom CSS to style the Streamlit interface to look premium, modern,
    and dark-themed (with glassmorphism cards and smooth transitions).
    """
    custom_css = """
    <style>
    /* Import modern typography from Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap');

    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Inter', sans-serif !important;
        color: #f3f4f6 !important;
    }
    
    h1, h2, h3, h4, h5, h6, .gradient-header {
        font-family: 'Outfit', sans-serif !important;
    }
    
    code, pre, [data-testid="stMarkdown"] code {
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.88rem !important;
    }

    /* Ultra-Premium Obsidian & Mesh Gradient background */
    .stApp {
        background-color: #030712 !important;
        background-image: 
            radial-gradient(circle at 15% 15%, rgba(99, 102, 241, 0.15) 0%, transparent 45%),
            radial-gradient(circle at 85% 85%, rgba(168, 85, 247, 0.1) 0%, transparent 45%),
            radial-gradient(circle at 50% 50%, rgba(219, 39, 119, 0.04) 0%, transparent 50%) !important;
        color: #f3f4f6;
    }
    
    /* Modify sidebar style to make it integrated, glassmorphic, and sleek */
    section[data-testid="stSidebar"] {
        background-color: #060913 !important;
        border-right: 1px solid rgba(99, 102, 241, 0.08) !important;
        box-shadow: 4px 0 24px rgba(0, 0, 0, 0.6) !important;
        padding-top: 1rem;
    }
    
    /* Header decoration */
    .gradient-header {
        background: linear-gradient(135deg, #818cf8 0%, #c084fc 50%, #f472b6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 3rem;
        letter-spacing: -0.05em;
        margin-bottom: 0.2rem;
    }
    
    .subtitle-text {
        font-size: 1.1rem;
        color: #94a3b8;
        margin-bottom: 2rem;
        font-weight: 400;
        line-height: 1.6;
    }

    /* Glassmorphism Containers (Custom cards) */
    .glass-card {
        background: rgba(255, 255, 255, 0.015);
        border: 1px solid rgba(255, 255, 255, 0.04);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 20px;
        backdrop-filter: blur(16px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .glass-card:hover {
        border-color: rgba(129, 140, 248, 0.25);
        background: rgba(255, 255, 255, 0.025);
        transform: translateY(-3px);
        box-shadow: 0 12px 40px rgba(99, 102, 241, 0.08);
    }

    /* Custom Cards Left-Accent Colors */
    .card-accent-green { border-left: 4px solid #10b981; }
    .card-accent-blue { border-left: 4px solid #3b82f6; }
    .card-accent-purple { border-left: 4px solid #8b5cf6; }
    .card-accent-pink { border-left: 4px solid #ec4899; }
    .card-accent-yellow { border-left: 4px solid #f59e0b; }
    .card-accent-red { border-left: 4px solid #ef4444; }
    .card-accent-indigo { border-left: 4px solid #6366f1; }

    /* Complete Overhaul of Streamlit Expanders (make them gorgeous float cards) */
    div[data-testid="stExpander"] {
        background: rgba(255, 255, 255, 0.01) !important;
        border: 1px solid rgba(255, 255, 255, 0.03) !important;
        border-radius: 14px !important;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.25) !important;
        backdrop-filter: blur(12px) !important;
        margin-bottom: 15px !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }
    
    div[data-testid="stExpander"]:hover {
        border-color: rgba(129, 140, 248, 0.15) !important;
        box-shadow: 0 8px 30px rgba(99, 102, 241, 0.06) !important;
        transform: translateY(-1px) !important;
    }
    
    div[data-testid="stExpander"] summary {
        padding: 14px 20px !important;
        color: #cbd5e1 !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        border-radius: 14px !important;
        transition: color 0.2s ease !important;
    }
    
    div[data-testid="stExpander"] summary:hover {
        color: #818cf8 !important;
        background: rgba(255, 255, 255, 0.005) !important;
    }
    
    div[data-testid="stExpander"] [data-testid="stExpanderDetails"] {
        padding: 5px 20px 20px 20px !important;
        border-top: 1px solid rgba(255, 255, 255, 0.02) !important;
    }

    /* Style the sidebar inputs and selectboxes */
    section[data-testid="stSidebar"] .stSelectbox [data-baseweb="select"] {
        background-color: #0b0e17 !important;
        border: 1px solid rgba(99, 102, 241, 0.1) !important;
        border-radius: 10px !important;
        color: #f1f5f9 !important;
        transition: border-color 0.2s ease !important;
    }
    
    section[data-testid="stSidebar"] .stSelectbox [data-baseweb="select"]:focus-within {
        border-color: #818cf8 !important;
    }
    
    /* Make the sidebar slider match premium colors */
    div[data-testid="stSlider"] {
        background: rgba(255, 255, 255, 0.012) !important;
        border: 1px solid rgba(255, 255, 255, 0.03) !important;
        border-radius: 14px !important;
        padding: 16px 20px 20px 20px !important;
        margin-top: 5px !important;
        margin-bottom: 20px !important;
        backdrop-filter: blur(10px) !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2) !important;
    }
    
    /* Make the slider handle premium */
    div[role="slider"] {
        background-color: #818cf8 !important;
        box-shadow: 0 0 12px rgba(129, 140, 248, 0.7) !important;
        border: 2px solid #ffffff !important;
        transition: transform 0.1s ease !important;
    }
    
    div[role="slider"]:hover {
        transform: scale(1.1) !important;
    }
    
    /* Active track color */
    div[data-testid="stSlider"] div[data-style="true"] {
        background: linear-gradient(90deg, #6366f1, #8b5cf6) !important;
    }
    
    /* Sleek container headers in sidebar */
    .sidebar-section-header {
        display: flex;
        align-items: center;
        gap: 10px;
        margin-top: 30px;
        margin-bottom: 15px;
        padding-bottom: 8px;
        border-bottom: 1px solid rgba(99, 102, 241, 0.08);
    }
    
    .sidebar-section-header span {
        font-size: 0.82rem;
        font-weight: 700;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    }
    
    .section-icon {
        width: 16px;
        height: 16px;
        color: #818cf8;
        filter: drop-shadow(0 0 4px rgba(129, 140, 248, 0.4));
    }

    /* Glowing status dots instead of emojis */
    .status-dot {
        display: inline-block;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        margin-right: 8px;
    }
    
    .status-dot-active {
        background-color: #34d399;
        box-shadow: 0 0 8px #34d399;
    }
    
    .status-dot-missing {
        background-color: #fbbf24;
        box-shadow: 0 0 8px #fbbf24;
    }

    /* Status Badges */
    .status-badge-container {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        margin-bottom: 20px;
    }
    
    .status-badge {
        display: inline-flex;
        align-items: center;
        padding: 6px 14px;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 600;
        letter-spacing: 0.02em;
    }
    
    .status-active {
        background-color: rgba(16, 185, 129, 0.06);
        color: #34d399;
        border: 1px solid rgba(16, 185, 129, 0.15);
    }
    
    .status-missing {
        background-color: rgba(245, 158, 11, 0.06);
        color: #fbbf24;
        border: 1px solid rgba(245, 158, 11, 0.15);
    }

    /* Custom styles for Streamlit primary run buttons */
    button[data-testid="baseButton-primary"] {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 50%, #db2777 100%) !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 12px 24px !important;
        font-weight: 700 !important;
        font-size: 0.95rem !important;
        text-transform: uppercase !important;
        letter-spacing: 0.05em !important;
        box-shadow: 0 4px 20px rgba(99, 102, 241, 0.3) !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        width: 100%;
        text-shadow: 0 1px 2px rgba(0, 0, 0, 0.2);
    }
    
    button[data-testid="baseButton-primary"]:hover {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 50%, #c026d3 100%) !important;
        box-shadow: 0 6px 25px rgba(99, 102, 241, 0.5) !important;
        transform: translateY(-2px) scale(1.01) !important;
    }
    
    button[data-testid="baseButton-primary"]:active {
        transform: translateY(1px) scale(0.99) !important;
    }

    /* Style example buttons as premium pill tags (secondary buttons) */
    button[data-testid="baseButton-secondary"] {
        background: rgba(255, 255, 255, 0.015) !important;
        color: #94a3b8 !important;
        border: 1px solid rgba(255, 255, 255, 0.05) !important;
        border-radius: 20px !important;
        font-size: 0.85rem !important;
        font-weight: 500 !important;
        padding: 6px 18px !important;
        transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }
    
    button[data-testid="baseButton-secondary"]:hover {
        background: rgba(129, 140, 248, 0.08) !important;
        color: #818cf8 !important;
        border-color: rgba(129, 140, 248, 0.25) !important;
        transform: translateY(-1px) !important;
        box-shadow: 0 4px 12px rgba(99, 102, 241, 0.05) !important;
    }
    
    button[data-testid="baseButton-secondary"]:active {
        transform: translateY(1px) !important;
    }

    /* Style textareas to look modern and premium */
    .stTextArea textarea {
        background-color: #090d16 !important;
        border: 1px solid rgba(99, 102, 241, 0.15) !important;
        color: #f1f5f9 !important;
        border-radius: 12px !important;
        padding: 14px !important;
        font-family: inherit !important;
        box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.25) !important;
        transition: all 0.3s ease !important;
    }
    
    .stTextArea textarea:focus {
        border-color: #818cf8 !important;
        box-shadow: 0 0 15px rgba(129, 140, 248, 0.2), inset 0 2px 4px rgba(0, 0, 0, 0.25) !important;
    }

    /* Custom Accent Subheadings */
    .parameter-title {
        color: #a78bfa;
        font-size: 1.05rem;
        font-weight: 700;
        margin-top: 15px;
        margin-bottom: 5px;
        display: flex;
        align-items: center;
        gap: 6px;
    }

    /* Tab header customization */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.04);
    }

    .stTabs [data-baseweb="tab"] {
        height: 40px;
        white-space: pre-wrap;
        background-color: transparent;
        border-radius: 6px 6px 0px 0px;
        color: #94a3b8;
        font-weight: 500;
        font-size: 0.9rem;
        border: none;
        padding: 0px 16px;
        transition: all 0.2s ease;
    }

    .stTabs [data-baseweb="tab"]:hover {
        color: #cbd5e1;
    }

    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        color: #a78bfa;
        font-weight: 600;
        border-bottom: 2px solid #a78bfa;
    }

    /* Scrollbar Styling */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    ::-webkit-scrollbar-track {
        background: #030712;
    }
    ::-webkit-scrollbar-thumb {
        background: rgba(255, 255, 255, 0.08);
        border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: rgba(99, 102, 241, 0.2);
    }
    </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)

def render_provider_status(provider: str, is_active: bool):
    """
    Renders connection status badge for a provider using CSS status dots instead of cartoon emojis.
    """
    status_class = "status-active" if is_active else "status-missing"
    dot_class = "status-dot-active" if is_active else "status-dot-missing"
    status_text = "Active" if is_active else "Key Missing"
    badge_html = f"""
    <div class="status-badge {status_class}">
        <span class="status-dot {dot_class}"></span>
        <span>{provider}: {status_text}</span>
    </div>
    """
    return badge_html

def get_sidebar_header_html(title: str, icon_type: str) -> str:
    """
    Renders beautiful, premium SVG icons for sidebar section headers.
    """
    # High-quality SVG icons
    icons = {
        "status": '<svg class="section-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M18 10h-1.26A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z"/></svg>',
        "provider": '<svg class="section-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"/></svg>',
        "settings": '<svg class="section-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>',
        "target": '<svg class="section-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>'
    }
    
    icon_svg = icons.get(icon_type, '')
    return f"""
    <div class="sidebar-section-header">
        {icon_svg}
        <span>{title}</span>
    </div>
    """

