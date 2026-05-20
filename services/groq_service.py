import json
from groq import Groq
from services.base_provider import BaseProvider
from utils.config import get_api_key
from prompts.templates import PROMPT_ENGINEER_SYSTEM_PROMPT

class GroqService(BaseProvider):
    """
    Groq API Integration.
    Leverages high-speed Inference via 'llama-3.3-70b-versatile'
    with native response_format json_object overrides.
    """
    
    def __init__(self):
        api_key = get_api_key("groq")
        if not api_key:
            raise ValueError("Groq API Key is not available. Please verify your environment or entry.")
        self.client = Groq(api_key=api_key)
        self.model_name = "llama-3.3-70b-versatile"

    def generate_prompt(self, simple_prompt: str, category: str, temperature: float = 0.7, max_tokens: int = 2048) -> dict:
        user_content = f"Target Optimization Domain/Category: {category}\nBasic Input Prompt: \"{simple_prompt}\""
        
        try:
            # Connect using Groq client, enforcing json_object structure
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": PROMPT_ENGINEER_SYSTEM_PROMPT},
                    {"role": "user", "content": user_content}
                ],
                temperature=temperature,
                max_tokens=max_tokens,
                response_format={"type": "json_object"}
            )
            
            raw_content = response.choices[0].message.content
            if not raw_content:
                raise ValueError("Empty response received from Groq.")
                
            parsed_data = json.loads(raw_content, strict=False)
            return parsed_data
            
        except json.JSONDecodeError as jde:
            raise RuntimeError(f"Groq returned non-parseable JSON content: {str(jde)}\nResponse content: {raw_content}")
        except Exception as e:
            raise RuntimeError(f"Groq API Error: {str(e)}")
