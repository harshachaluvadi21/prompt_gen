from services.openai_service import OpenAIService
from services.gemini_service import GeminiService
from services.groq_service import GroqService
from services.anthropic_service import AnthropicService
from utils.config import is_provider_available

def get_provider(provider_name: str):
    """
    Dynamically instantiates and routes to the selected LLM provider service.
    
    Parameters:
    - provider_name (str): Chosen provider name ('openai', 'gemini', 'groq', or 'claude').
    
    Returns:
    - BaseProvider: Instantiated provider object.
    """
    clean_name = provider_name.strip().lower()
    
    if clean_name == "openai":
        return OpenAIService()
    elif clean_name == "gemini":
        return GeminiService()
    elif clean_name == "groq":
        return GroqService()
    elif clean_name in ("claude", "anthropic"):
        return AnthropicService()
    else:
        raise ValueError(f"Requested provider '{provider_name}' is not supported.")

def get_provider_status_map() -> dict:
    """
    Scans environment variable keys and RAM fallbacks to report active status for all providers.
    
    Returns:
    - dict: Provider name keys mapping to active booleans.
    """
    return {
        "OpenAI": is_provider_available("openai"),
        "Gemini": is_provider_available("gemini"),
        "Groq": is_provider_available("groq"),
        "Claude": is_provider_available("anthropic")
    }
