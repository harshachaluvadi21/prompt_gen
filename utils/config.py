import os
import streamlit as st
from dotenv import load_dotenv

# Automatically load local .env file if it exists
load_dotenv()

def get_api_key(provider: str) -> str:
    """
    Retrieve the API key for a given provider.
    Priority order:
    1. System environment variables or .env file (backend-level security).
    2. Streamlit Session State (RAM fallback entered by user in UI, never stored).
    """
    # Normalize provider name (e.g. Claude -> Anthropic)
    clean_provider = provider.strip().lower()
    if clean_provider in ("claude", "anthropic"):
        provider_name = "ANTHROPIC"
    else:
        provider_name = clean_provider.upper()
        
    env_key_name = f"{provider_name}_API_KEY"
    
    # 1. Try backend environment variable (from .env or OS environment)
    env_key = os.getenv(env_key_name)
    if env_key and env_key.strip() and not env_key.strip().startswith("your_") and not env_key.strip().startswith("YOUR_"):
        return env_key.strip()
    
    # 2. Try RAM fallback in Streamlit Session State (check both claude and anthropic suffixes)
    fallback_keys = [f"fallback_api_key_{clean_provider}"]
    if clean_provider == "claude":
        fallback_keys.append("fallback_api_key_anthropic")
    elif clean_provider == "anthropic":
        fallback_keys.append("fallback_api_key_claude")
        
    for key in fallback_keys:
        if key in st.session_state:
            session_val = st.session_state[key]
            if session_val and session_val.strip():
                return session_val.strip()
            
    return ""

def is_provider_available(provider: str) -> bool:
    """
    Returns True if an API key for the provider is loaded, otherwise False.
    """
    return bool(get_api_key(provider))
