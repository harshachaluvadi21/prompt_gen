import json
import streamlit as st
from openai import OpenAI
from services.base_provider import BaseProvider
from utils.config import get_api_key
from prompts.templates import PROMPT_ENGINEER_SYSTEM_PROMPT

class OpenAIService(BaseProvider):
    """
    OpenAI-specific API Implementation.
    Uses 'gpt-4o-mini' with native JSON-mode constraints.
    """
    
    def __init__(self):
        api_key = get_api_key("openai")
        if not api_key:
            raise ValueError("OpenAI API Key is not available. Please verify your environment or entry.")
        self.client = OpenAI(api_key=api_key)

    def generate_prompt(self, simple_prompt: str, category: str, temperature: float = 0.7, max_tokens: int = 2048) -> dict:
        user_content = f"Target Optimization Domain/Category: {category}\nBasic Input Prompt: \"{simple_prompt}\""
        
        try:
            # Call chat completions with JSON-mode structure
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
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
                raise ValueError("Empty response received from OpenAI.")
                
            parsed_data = json.loads(raw_content, strict=False)
            return parsed_data
            
        except json.JSONDecodeError as jde:
            raise RuntimeError(f"OpenAI returned non-parseable JSON content: {str(jde)}\nResponse content: {raw_content}")
        except Exception as e:
            raise RuntimeError(f"OpenAI API Error: {str(e)}")
