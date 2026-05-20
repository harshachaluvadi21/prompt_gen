import json
import google.generativeai as genai
from services.base_provider import BaseProvider
from utils.config import get_api_key
from prompts.templates import PROMPT_ENGINEER_SYSTEM_PROMPT

class GeminiService(BaseProvider):
    """
    Google Gemini SDK Integration.
    Uses 'gemini-1.5-flash' (or other configured Gemini models)
    with strict 'application/json' generation response configurations.
    """
    
    def __init__(self):
        api_key = get_api_key("gemini")
        if not api_key:
            raise ValueError("Gemini API Key is not available. Please verify your environment or entry.")
        
        # Configure API client locally
        genai.configure(api_key=api_key)
        self.model_name = "gemini-2.5-flash"

    def generate_prompt(self, simple_prompt: str, category: str, temperature: float = 0.7, max_tokens: int = 2048) -> dict:
        user_content = f"Target Optimization Domain/Category: {category}\nBasic Input Prompt: \"{simple_prompt}\""
        
        try:
            # Instantiate GenerativeModel with high-level system instruction
            model = genai.GenerativeModel(
                model_name=self.model_name,
                system_instruction=PROMPT_ENGINEER_SYSTEM_PROMPT
            )
            
            # Configure modern generation parameters, specifying application/json response format
            generation_config = genai.GenerationConfig(
                temperature=temperature,
                max_output_tokens=max_tokens,
                response_mime_type="application/json"
            )
            
            response = model.generate_content(
                contents=user_content,
                generation_config=generation_config
            )
            
            raw_content = response.text
            if not raw_content:
                raise ValueError("Empty response received from Gemini.")
            
            # Sanitization helper to handle edge-cases where models wrap JSON inside markdown blocks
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
                # If standard parsing fails, attempt to repair the truncated JSON string
                repaired_json = repair_truncated_json(cleaned_content)
                return json.loads(repaired_json, strict=False)
            
        except Exception as e:
            raise RuntimeError(f"Gemini API Error or parsing failure: {str(e)}\n\n💡 Tip: Slide the 'Max Response Tokens' setting to 4000 in the sidebar to prevent truncation!")

def repair_truncated_json(broken_json: str) -> str:
    """
    A smart, lightweight JSON repair utility that closes open quotes, brackets, 
    and objects for truncated JSON structures, ensuring a clean fallback parse.
    """
    s = broken_json.strip()
    
    # 1. Handle open string quotes
    # Count unescaped double quotes to see if we are in the middle of a string value
    unescaped_quotes = 0
    in_string = False
    escaped = False
    
    for char in s:
        if char == '\\' and not escaped:
            escaped = True
        elif char == '"' and not escaped:
            in_string = not in_string
            escaped = False
        else:
            escaped = False
            
    if in_string:
        s += '"'  # Close the open string quote
        
    # 2. Reconstruct brace/bracket stack state
    stack = []
    in_string = False
    escaped = False
    
    for char in s:
        if char == '\\' and not escaped:
            escaped = True
        elif char == '"' and not escaped:
            in_string = not in_string
            escaped = False
        elif not in_string:
            if char in ('{', '['):
                stack.append(char)
            elif char in ('}', ']'):
                if stack:
                    stack.pop()
            escaped = False
        else:
            escaped = False
            
    # 3. Clean up trailing commas or colons before closing
    s = s.rstrip(', \n\r\t:')
    if s.endswith('{') or s.endswith('['):
        # If it cut off right at a brace, strip it
        s = s[:-1].rstrip(', \n\r\t:')
        
    # 4. Pop stack elements to safely close open scopes
    while stack:
        opener = stack.pop()
        if opener == '{':
            s += '}'
        elif opener == '[':
            s += ']'
            
    return s
