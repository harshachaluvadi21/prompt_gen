import time
import json
import streamlit as st
from utils.config import get_api_key, is_provider_available
from utils.helpers import inject_premium_styles, render_provider_status, get_sidebar_header_html
from prompts.templates import assemble_markdown_prompt
from services.router import get_provider, get_provider_status_map

# -----------------------------------------------------------------------------
# PAGE CONFIGURATION & AESTHETICS
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="AI Prompt Engineering Assistant",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject modern, premium dark CSS styling
inject_premium_styles()

# Initialize session state keys for prompt input and output persistence
if "input_prompt" not in st.session_state:
    st.session_state["input_prompt"] = ""
if "generation_output" not in st.session_state:
    st.session_state["generation_output"] = None
if "selected_provider" not in st.session_state:
    st.session_state["selected_provider"] = "OpenAI"

# Helper callback for clicking quick-start example buttons
def load_example(example_text):
    st.session_state["input_prompt"] = example_text
    # Clear previous output when loading a new example
    st.session_state["generation_output"] = None

# -----------------------------------------------------------------------------
# SIDEBAR CONTROL PANEL
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown('<div class="gradient-header" style="font-size: 1.5rem; margin-bottom: 0.1rem;">⚡ Control Panel</div>', unsafe_allow_html=True)
    st.markdown("Configure your AI architects and LLM model parameters securely.", unsafe_allow_html=True)
    st.markdown("<hr style='border-top: 1px solid rgba(255,255,255,0.05); margin-top: 5px; margin-bottom: 15px;' />", unsafe_allow_html=True)
    
    # 1. API Status and Secure Fallback Overlay
    st.markdown(get_sidebar_header_html("API Provider Status", "status"), unsafe_allow_html=True)
    status_map = get_provider_status_map()
    
    # Render indicators
    for provider, is_active in status_map.items():
        st.markdown(render_provider_status(provider, is_active), unsafe_allow_html=True)
    
    st.markdown("<div style='margin-bottom: 15px;'></div>", unsafe_allow_html=True)
    
    # Secure API Key Fallback Overlay
    # If a key is missing in the backend env, let the user input it securely for this session only
    missing_any = not all(status_map.values())
    if missing_any:
        with st.expander("🔑 Secure Key Fallback Input"):
            st.info("API keys entered here are stored strictly in-memory (RAM) for your current session and are never exposed or saved to disk.")
            
            for provider, is_active in status_map.items():
                if not is_active:
                    key_name = f"fallback_api_key_{provider.lower()}"
                    input_key = st.text_input(
                        f"Enter {provider} API Key",
                        type="password",
                        key=key_name,
                        help=f"This key overrides the missing {provider} key in the backend environment."
                    )
                    
            # Button to refresh indicators
            if st.button("Apply Keys"):
                # Rerun to refresh the status indicators instantly
                st.rerun()

    st.markdown("<hr style='border-top: 1px solid rgba(255,255,255,0.05); margin-top: 15px; margin-bottom: 15px;' />", unsafe_allow_html=True)

    # 2. Provider Selection
    st.markdown(get_sidebar_header_html("Selected Provider", "provider"), unsafe_allow_html=True)
    # Determine default provider selection based on availability
    available_list = [p for p, act in status_map.items() if act]
    default_provider_name = available_list[0] if available_list else "OpenAI"
    
    selected_provider = st.selectbox(
        "Choose AI Engine",
        options=["OpenAI", "Gemini", "Groq", "Claude"],
        index=["OpenAI", "Gemini", "Groq", "Claude"].index(default_provider_name) if default_provider_name in ["OpenAI", "Gemini", "Groq", "Claude"] else 0
    )
    st.session_state["selected_provider"] = selected_provider

    # 3. Model Configuration
    st.markdown(get_sidebar_header_html("Generation Settings", "settings"), unsafe_allow_html=True)
    temperature = st.slider(
        "Sampling Temperature",
        min_value=0.0,
        max_value=1.2,
        value=0.7,
        step=0.05,
        help="Higher values make outputs more creative, lower values make them more structured and deterministic."
    )
    
    max_tokens = st.slider(
        "Max Response Tokens",
        min_value=500,
        max_value=4000,
        value=4000,
        step=100,
        help="The maximum length of the generated structured prompt."
    )

    # 4. Optimization Category Selection
    st.markdown(get_sidebar_header_html("Optimization Target", "target"), unsafe_allow_html=True)
    category = st.selectbox(
        "Optimize for Domain",
        options=[
            "Coding / Full-stack Development",
            "AI Agents / Cursor Projects",
            "CRUD Apps / Systems",
            "OCR / Vision Systems",
            "Dashboards / Analytics",
            "Chatbot Development",
            "Resume Optimization",
            "General Prompt Engineering"
        ],
        index=0
    )

    # Footer note inside sidebar
    st.markdown(
        """
        <div style='font-size: 0.75rem; color: #4b5563; margin-top: 2rem; text-align: center;'>
            Secure Architecture: Zero-exposure local execution.
        </div>
        """,
        unsafe_allow_html=True
    )

# -----------------------------------------------------------------------------
# MAIN WORKSPACE AREA
# -----------------------------------------------------------------------------
col_main, col_spacing = st.columns([12, 1])

with col_main:
    # App Premium Gradient Title
    st.markdown('<h1 class="gradient-header">Prompt Architect</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle-text">Instantly transform basic prompts into structured, production-grade system instructions powered by OpenAI, Gemini, Groq, and Claude.</p>', unsafe_allow_html=True)

    # Quick Start Shot / Example buttons
    st.markdown("<p style='font-size:0.85rem; color:#94a3b8; font-weight:600; margin-bottom: 8px;'>⚡ Interactive Quick-Start Examples</p>", unsafe_allow_html=True)
    col_ex1, col_ex2, col_ex3 = st.columns(3)
    
    with col_ex1:
        if st.button("💬 Chatbot in Python", use_container_width=True, help="Load: build a chatbot using python"):
            load_example("build a chatbot using python")
            st.rerun()
            
    with col_ex2:
        if st.button("💻 MERN CRUD Stack", use_container_width=True, help="Load: create a MERN CRUD application"):
            load_example("create a MERN CRUD application")
            st.rerun()
            
    with col_ex3:
        if st.button("📊 AI Expense Tracker", use_container_width=True, help="Load: build AI expense tracker"):
            load_example("build AI expense tracker")
            st.rerun()

    st.markdown("<div style='margin-bottom: 25px;'></div>", unsafe_allow_html=True)

    # Simple Prompt Text Area
    # Value is fetched dynamically from st.session_state
    input_text = st.text_area(
        "Enter your simple, basic prompt:",
        value=st.session_state["input_prompt"],
        placeholder="Type what you want to build or achieve (e.g., 'design a microservice for email queues', 'optimize my python resume')",
        height=140,
        help="Provide a brief description of your task or goal."
    )
    # Sync visual textarea modifications directly back to session_state
    st.session_state["input_prompt"] = input_text

    # Main Action Call
    col_btn, col_info = st.columns([4, 8])
    
    with col_btn:
        generate_clicked = st.button("🚀 Transform Prompt", use_container_width=True, type="primary")
        
    with col_info:
        # Show what provider and model will be used
        provider_key_status = is_provider_available(selected_provider)
        if provider_key_status:
            model_display_names = {
                "OpenAI": "gpt-4o-mini",
                "Gemini": "gemini-2.5-flash",
                "Groq": "llama-3.3-70b-versatile",
                "Claude": "claude-3-5-sonnet-20241022"
            }
            active_model = model_display_names.get(selected_provider, "unknown")
            st.markdown(f"<p style='color: #6366f1; font-size: 0.85rem; margin-top: 10px; font-weight: 500;'>Will use: <strong>{selected_provider} Engine</strong> ({active_model})</p>", unsafe_allow_html=True)
        else:
            st.markdown(f"<p style='color: #fbbf24; font-size: 0.85rem; margin-top: 10px; font-weight: 500;'>⚠️ Selected provider <strong>{selected_provider}</strong> is missing API keys! Input them in the sidebar.</p>", unsafe_allow_html=True)

    # -----------------------------------------------------------------------------
    # GENERATION PIPELINE EXECUTION
    # -----------------------------------------------------------------------------
    if generate_clicked:
        # 1. Validation Checks
        if not input_text.strip():
            st.error("❌ Validation Error: Please enter a basic prompt before transformation.")
        elif not provider_key_status:
            st.error(f"❌ Configuration Error: The selected provider '{selected_provider}' is not configured. Please supply an API key in your `.env` file or use the secure sidebar fallback.")
        else:
            # Create interactive steps to make the loading sequence premium
            spinner_placeholder = st.empty()
            
            try:
                # Sequential loader messages to engage the user
                with st.spinner("🚀 Activating Prompt Architect Engine..."):
                    # Record start time
                    start_time = time.time()
                    
                    # Instantiate designated provider dynamically via Router
                    api_service = get_provider(selected_provider)
                    
                    # Generate response
                    structured_response = api_service.generate_prompt(
                        simple_prompt=input_text,
                        category=category,
                        temperature=temperature,
                        max_tokens=max_tokens
                    )
                    
                    # Calculate execution time
                    elapsed_time = round(time.time() - start_time, 2)
                    
                    # Format output into standardized markdown
                    markdown_prompt = assemble_markdown_prompt(structured_response)
                    
                    # Save results in session state for persistence across interactions
                    st.session_state["generation_output"] = {
                        "structured_json": structured_response,
                        "markdown_prompt": markdown_prompt,
                        "time_elapsed": elapsed_time,
                        "provider": selected_provider
                    }
                    
                st.success(f"⚡ Success! Prompt optimized using {selected_provider} in {elapsed_time}s.")
                
            except Exception as ex:
                st.error("❌ Generation Failure")
                st.exception(ex)

    # -----------------------------------------------------------------------------
    # RENDER GENERATED PROMPT OUTPUT
    # -----------------------------------------------------------------------------
    if st.session_state["generation_output"] is not None:
        output_data = st.session_state["generation_output"]
        parsed_json = output_data["structured_json"]
        markdown_prompt = output_data["markdown_prompt"]
        
        st.markdown("<hr style='border-top: 1px solid rgba(255,255,255,0.06); margin-top: 30px; margin-bottom: 25px;' />", unsafe_allow_html=True)
        st.markdown("### 🏆 Engineered Prompt Workspace")
        
        # Tabs for full visual flexibility
        tab1, tab2, tab3 = st.tabs(["✨ Premium Interactive View", "📝 Standard Markdown", "⚙️ Raw JSON Schema"])
        
        with tab1:
            st.markdown("The 7-parameter structured prompt is broken down below. You can view, tweak, and copy the individual sections.")
            
            # Persona Accordion
            with st.expander("**I. Persona**", expanded=True):
                st.markdown(f'<div class="glass-card card-accent-indigo"><strong>Role Assignment:</strong><br/>{parsed_json.get("persona", "Not specified")}</div>', unsafe_allow_html=True)
            
            # Context Accordion
            with st.expander("**II. Context**", expanded=True):
                st.markdown(f'<div class="glass-card card-accent-purple"><strong>Background & Motives:</strong><br/>{parsed_json.get("context", "Not specified")}</div>', unsafe_allow_html=True)
            
            # Input Data Accordion
            with st.expander("**III. Input Data Requirements**", expanded=False):
                st.markdown(f'<div class="glass-card card-accent-blue"><strong>Data Requirements:</strong><br/>{parsed_json.get("input_data", "Not specified")}</div>', unsafe_allow_html=True)
            
            # Instructions Accordion
            with st.expander("**IV. Step-by-Step Instructions & Reasoning Flow**", expanded=True):
                instructions = parsed_json.get("instructions", [])
                st.markdown('<div class="glass-card card-accent-green"><strong>Step-by-step Directives:</strong>', unsafe_allow_html=True)
                if isinstance(instructions, list):
                    for idx, inst in enumerate(instructions):
                        st.markdown(f"{idx+1}. {inst}")
                else:
                    st.markdown(instructions)
                st.markdown('</div>', unsafe_allow_html=True)
            
            # Output Structure Accordion
            with st.expander("**V. Output Structure & Formatting Specifications**", expanded=False):
                st.markdown(f'<div class="glass-card card-accent-pink"><strong>Expected Output Specifications:</strong><br/>{parsed_json.get("output_structure", "Not specified")}</div>', unsafe_allow_html=True)
            
            # Constraints Accordion
            with st.expander("**VI. Negative Constraints & Safety Boundaries**", expanded=True):
                constraints = parsed_json.get("constraints", [])
                st.markdown('<div class="glass-card card-accent-red"><strong>Negative Instructions & Safety Guardrails:</strong>', unsafe_allow_html=True)
                if isinstance(constraints, list):
                    for c in constraints:
                        st.markdown(f"- {c}")
                else:
                    st.markdown(constraints)
                st.markdown('</div>', unsafe_allow_html=True)
                
            # Shots / Examples Accordion
            with st.expander("**VII. Few-Shot Demonstrations & Reference Examples**", expanded=False):
                st.markdown(f'<div class="glass-card card-accent-yellow"><strong>Few-Shot Demonstrations:</strong><br/>{parsed_json.get("examples", "Not specified")}</div>', unsafe_allow_html=True)

        with tab2:
            st.markdown("Below is the consolidated ready-to-copy Markdown prompt. Click the copy icon in the upper-right corner of the codeblock to copy instantly.")
            
            # Show markdown code block (Streamlit code has native copy-to-clipboard functionality)
            st.code(markdown_prompt, language="markdown")
            
            # Integrated download option
            st.download_button(
                label="📥 Download Engineered Prompt (.md)",
                data=markdown_prompt,
                file_name="engineered_prompt.md",
                mime="text/markdown",
                use_container_width=True
            )
            
        with tab3:
            st.markdown("Raw JSON payload structure returned by the prompt-engineering service provider:")
            st.json(parsed_json)

    # -----------------------------------------------------------------------------
    # FOOTER
    # -----------------------------------------------------------------------------
    st.markdown(
        """
        <div class="footer-container">
            <p><strong>Prompt Architect v1.0.0</strong> — Designed for Secure Prompt Engineering & Systems Design.</p>
            <p style='font-size: 0.7rem; color: #4b5563; margin-top: 5px;'>Powered by Python, Streamlit, and modern API Gateways.</p>
        </div>
        """,
        unsafe_allow_html=True
    )
