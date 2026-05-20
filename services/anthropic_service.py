import json
import anthropic
from services.base_provider import BaseProvider
from utils.config import get_api_key
from prompts.templates import PROMPT_ENGINEER_SYSTEM_PROMPT

class AnthropicService(BaseProvider):
    """
    Anthropic Claude SDK Integration.
    Uses 'claude-3-5-sonnet-20241022' for premium prompt architect generation.
    """
    
    def __init__(self):
        api_key = get_api_key("anthropic")
        if not api_key:
            raise ValueError("Anthropic API Key is not available. Please verify your environment or entry.")
        self.client = anthropic.Anthropic(api_key=api_key)
        self.model_name = "claude-3-5-sonnet-20241022"

    def generate_prompt(self, simple_prompt: str, category: str, temperature: float = 0.7, max_tokens: int = 2048) -> dict:
        user_content = f"Target Optimization Domain/Category: {category}\nBasic Input Prompt: \"{simple_prompt}\""
        
        try:
            # Anthropic handles system prompts as a dedicated high-level parameter
            response = self.client.messages.create(
                model=self.model_name,
                max_tokens=max_tokens,
                temperature=temperature,
                system=PROMPT_ENGINEER_SYSTEM_PROMPT,
                messages=[
                    {"role": "user", "content": user_content}
                ]
            )
            
            raw_content = response.content[0].text
            if not raw_content:
                raise ValueError("Empty response received from Anthropic.")
                
            # Clean possible markdown wrap blocks
            cleaned_content = raw_content.strip()
            if cleaned_content.startswith("```json"):
                cleaned_content = cleaned_content[7:]
            if cleaned_content.endswith("```"):
                cleaned_content = cleaned_content[:-3]
            cleaned_content = cleaned_content.strip()
            
            try:
                parsed_data = json.loads(cleaned_content, strict=False)
                return parsed_data
            except json.JSONDecodeError:
                # If standard parsing fails due to token limits, attempt to repair the truncated JSON string
                from services.gemini_service import repair_truncated_json
                repaired_json = repair_truncated_json(cleaned_content)
                return json.loads(repaired_json, strict=False)
                
        except Exception as e:
            raise RuntimeError(f"Anthropic API Error or parsing failure: {str(e)}\n\n💡 Tip: Slide the 'Max Response Tokens' setting to 4000 in the sidebar to prevent truncation!")
