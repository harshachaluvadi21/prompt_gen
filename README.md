# ⚡ AI-Powered Prompt Engineering Assistant

A premium, production-ready **Prompt Engineering Platform** built with **Python & Streamlit** that automatically refines basic prompts into professionally structured, highly optimized system instructions. 

It implements a robust, 7-parameter engineering framework and supports three state-of-the-art AI engines dynamically: **OpenAI**, **Google Gemini**, and **Groq Cloud**.

---

## ✨ Features
1. **7-Parameter Framework**: Transforms basic inputs into standardized, professional prompts containing:
   - **Persona**: Authoritative expertise roles
   - **Context**: Motives, target audience, and business context
   - **Input Data**: Structural definition of raw variables
   - **Instructions**: Granular step-by-step reasoning steps
   - **Output Structure**: Strict layout specs (JSON/Markdown)
   - **Constraints**: Bulletproof boundary constraints & security rules
   - **Shots / Examples**: Highly relevant few-shot examples
2. **Multi-Provider AI Engine**: Supports dynamic routing between:
   - **OpenAI API** (`gpt-4o-mini` - natively structured output JSON mode)
   - **Google Gemini API** (`gemini-1.5-flash` - JSON output structure configuration)
   - **Groq Cloud API** (`llama-3.3-70b-versatile` - high-speed JSON mode)
3. **Dynamic Routing & API Connection Status**: Reports availability status of each provider (`Active` vs. `Key Missing`) at a glance.
4. **Secure Backend-First Secrets**: API keys are parsed securely from the backend `.env` file and are never exposed to the frontend or system logs.
5. **Secure RAM Key Fallback**: If backend keys are missing, users can input keys inside a secure sidebar overlay. These keys exist only in RAM (`st.session_state`) during active browser sessions and are never persisted to disk.
6. **Premium UI/UX Design**: Fully customized modern dark-mode interface featuring glassmorphic accents, glowing hover states, tabbed layouts, and responsive accordion views.
7. **One-Click Actions**: Built-in clipboard copying and file exporting (`.md`) widgets.

---

## 📂 Folder Structure

```text
prompt_gen/
│
├── app.py                  # Main Streamlit UI frontend entry point
├── requirements.txt        # Package dependencies
├── .env                    # Secure local API key storage (git-ignored)
├── .env.example            # Environment variables placeholder template
├── README.md               # User manual and deployment instructions
│
├── prompts/
│   ├── __init__.py
│   └── templates.py        # Core system prompts & structured JSON-to-markdown builders
│
├── services/
│   ├── __init__.py
│   ├── base_provider.py    # Interface defining standard LLM execution signature
│   ├── openai_service.py   # OpenAI API connection service
│   ├── gemini_service.py   # Google Gemini API connection service
│   ├── groq_service.py     # Groq API connection service
│   └── router.py           # Dynamic API router and credential state mapper
│
└── utils/
    ├── __init__.py
    ├── config.py           # Dotenv environment variables loader and resolution logic
    └── helpers.py          # UI/UX helpers: CSS style injections, status badges
```

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.9 or higher installed on your machine.
- Pip (Python Package Manager).

### 2. Installation
Clone or navigate to the project directory and install the required dependencies:

```bash
# Install dependencies from requirements.txt
pip install -r requirements.txt
```

### 3. API Keys Configuration
Create a `.env` file in the root directory to store your API keys safely. You can copy the template provided:

```bash
# Copy template file
cp .env.example .env
```

Open `.env` in a text editor and populate your keys:
```env
OPENAI_API_KEY=your-actual-openai-api-key
GEMINI_API_KEY=your-actual-gemini-api-key
GROQ_API_KEY=your-actual-groq-api-key
```

*Note: If you leave keys blank in the `.env` file, the application remains fully usable. You can securely input your keys dynamically inside the application's sidebar fallback input.*

### 4. Running the Application
Launch the Streamlit dev server:

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser to interact with the platform.

---

## 🔒 Security Best Practices

1. **Environment Separation**: Never hardcode API keys anywhere in your codebase. This project enforces backend loading via `python-dotenv`.
2. **Version Control Safety**: The `.env` file is meant for local use and contains highly sensitive credentials. Add `.env` to your `.gitignore` to prevent committing it:
   ```text
   # .gitignore
   .env
   __pycache__/
   .streamlit/
   ```
3. **Frontend Isolation**: Frontend elements communicate exclusively via python service classes (`OpenAIService`, `GeminiService`, `GroqService`), ensuring that keys are processed fully inside the backend memory heap and are never exposed as string constants to client-side scripts.
4. **Session State Transient Storage**: Keys entered in the dynamic UI overlay live in Streamlit's session state. They reside temporarily in standard RAM space allocated to the client's socket thread and are erased immediately when the user closes their browser window or resets the session.

---

## 🎓 Prompt Optimization Domain Matrix
The platform optimizes the output prompt depending on your chosen target:
- **Coding / Full-stack Development**: Emphasizes modular architectural design, clean coding habits (DRY, SOLID), test automation coverage, and secure programming practices.
- **AI Agents / Cursor Projects**: Optimized for Claude, Cursor, or GPT agents with strict instruction workflows, step-by-step reasoning triggers, and state/context management rules.
- **CRUD Apps / Systems**: Focuses on data model definitions, database relations, endpoint routings, schema designs, and inputs validation.
- **OCR / Vision Systems**: Highlights spatial coordinates parsing, page layout analytics, noise tolerance, and document text block extraction strategies.
- **Dashboards / Analytics**: Elevates UX layouts, interactive filtering criteria, modern visual libraries, and response performance rules.
- **Chatbot Development**: Tailored conversational structures, semantic safety policies, multi-turn dialogue management, and safe fallback phrases.
- **Resume Optimization**: Focuses on STAR (Situation, Task, Action, Result) structure patterns, metrics-driven bullet structures, impact-based action verbs, and ATS alignment.
