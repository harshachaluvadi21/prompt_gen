from abc import ABC, abstractmethod

class BaseProvider(ABC):
    """
    Abstract Base Class for LLM API Providers.
    Ensures unified inputs and outputs across OpenAI, Gemini, and Groq.
    """
    
    @abstractmethod
    def generate_prompt(self, simple_prompt: str, category: str, temperature: float = 0.7, max_tokens: int = 2048) -> dict:
        """
        Generates a structured prompt based on a basic prompt and category.
        
        Parameters:
        - simple_prompt (str): The raw input prompt entered by the user.
        - category (str): The optimization target (e.g., Coding, OCR, Agents).
        - temperature (float): LLM sampling temperature.
        - max_tokens (int): Max token response limit.
        
        Returns:
        - dict: A parsed JSON dictionary containing the 7 parameters:
                ['persona', 'context', 'input_data', 'instructions', 'output_structure', 'constraints', 'examples']
        """
        pass
