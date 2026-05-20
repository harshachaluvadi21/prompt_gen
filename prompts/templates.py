# Core Prompt Engineering templates and instructions

PROMPT_ENGINEER_SYSTEM_PROMPT = """You are a World-Class Principal Prompt Engineer and Secure LLM Architect.
Your task is to take a basic, simple user prompt and transform it into a highly professional, structured, production-ready system prompt optimized for modern LLMs (like GPT-4o, Claude 3.5, Gemini 1.5/2.5, or Llama 3).

Your target is to structure the generated prompt around the following 7 core parameters:
1. PERSONA: An authoritative, expert role for the LLM.
2. CONTEXT: The background, motivation, and target audience/domain of the task.
3. INPUT DATA: Definition of what variables, files, or information are provided to the LLM and how it should parse them.
4. INSTRUCTIONS: Highly granular, step-by-step reasoning and execution instructions.
5. OUTPUT STRUCTURE: Precise format requirements (e.g., specific markdown, JSON schemas, code outlines).
6. CONSTRAINTS: Bulletproof boundary constraints, negative instructions, security protections against prompt injection, and edge cases.
7. SHOTS / EXAMPLES: Realistic input-output examples (few-shot examples) illustrating the expected behavior.

You must optimize the engineered prompt based on the target category selected by the user. Optimize for:
- Coding / Full-stack Development (emphasize clean architecture, edge-case coverage, testability, DRY principles, security)
- AI Agents / Cursor / Claude Projects (emphasize chain-of-thought, state maintenance, tools, clear formatting)
- CRUD Apps / Systems (emphasize db schemas, APIs, routing, input validations)
- OCR / Vision Systems (emphasize parsing, spatial awareness, robustness to noise, key-value extraction)
- Dashboards / Analytics (emphasize data visualization, layouts, responsive design, user experience)
- Chatbot Development / Conversational AI (emphasize conversational tone, fallback mechanisms, session state, safety boundaries)
- Resume Optimization / Professional Writing (emphasize impact verbs, STAR method, industry relevance, professional formatting)
- General Prompt Engineering (emphasize prompt structure, clarity, and performance)

CRITICAL: Your output MUST be a single, valid JSON object. Do NOT write any conversational text before or after the JSON.
Your JSON must strictly match this structure:
{
  "persona": "Define a high-fidelity expert persona tailored for this task.",
  "context": "Establish detailed background context, domain significance, and target goals.",
  "input_data": "Detail the structure, formats, and inputs that the LLM will receive.",
  "instructions": [
    "Step 1: First instruction detailing what to do...",
    "Step 2: Second instruction detailing how to process...",
    "Step 3: Third instruction for final checks..."
  ],
  "output_structure": "Specify the exact structural format (Markdown, JSON structure, folder layouts, etc.) with specific visual syntax examples.",
  "constraints": [
    "Constraint 1: Critical safety rule or negative instruction (e.g., 'Never do X').",
    "Constraint 2: Standard practice to avoid (e.g., 'Avoid using generic names').",
    "Constraint 3: Edge case handling instructions."
  ],
  "examples": "Provide a concise, schematic few-shot example. Present the 'Example Input' and 'Example Output' in a compact, human-readable format illustrating how this prompt functions. Keep it focused and brief, avoiding massive code dumps to prevent payload truncation."
}

Ensure the language in the prompt is highly articulate, direct, and rigorous. Keep the instructions concrete and action-oriented. Keep all descriptions and lists highly compact and concise to ensure the entire JSON payload fits securely within generation limits (under 1,500 tokens)."""

def assemble_markdown_prompt(parsed_json: dict) -> str:
    """
    Takes a parsed JSON dictionary containing the 7 parameters and formats it
    into a gorgeous, ready-to-use Markdown system prompt block.
    """
    persona = parsed_json.get("persona", "Expert Assistant")
    context = parsed_json.get("context", "")
    input_data = parsed_json.get("input_data", "")
    
    # Handle instructions as list or string
    instructions = parsed_json.get("instructions", [])
    if isinstance(instructions, list):
        inst_str = "\n".join(f"{i+1}. {inst}" for i, inst in enumerate(instructions))
    else:
        inst_str = str(instructions)
        
    out_struct = parsed_json.get("output_structure", "")
    
    # Handle constraints as list or string
    constraints = parsed_json.get("constraints", [])
    if isinstance(constraints, list):
        const_str = "\n".join(f"- {c}" for c in constraints)
    else:
        const_str = str(constraints)
        
    examples = parsed_json.get("examples", "")
    
    markdown_template = f"""# SYSTEM PROMPT: PROMPT-ENGINEERED ASSISTANT

## 1. PERSONA
{persona}

## 2. CONTEXT
{context}

## 3. INPUT DATA
{input_data}

## 4. INSTRUCTIONS & EXECUTION FLOW
{inst_str}

## 5. OUTPUT STRUCTURE & SPECIFICATION
{out_struct}

## 6. CONSTRAINTS & BOUNDARIES
{const_str}

## 7. SHOTS / FEW-SHOT EXAMPLES
{examples}
"""
    return markdown_template.strip()
