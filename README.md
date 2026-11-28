# AI Writing Assistant

A CLI app that writes blog posts, emails, code explanations, and social media
posts using the OpenAI or Gemini API.

## Features
- 4 prompt templates (blog, email, code explanation, social post)
- Temperature control: presets (precise / balanced / creative) or a custom 0-2 value
- Output formats: Markdown, plain text, JSON
- Switch between OpenAI and Gemini
- Save results to `outputs/`

## Setup
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # then add your API key(s)
python app.py
```

## Structure
- `prompts.py`   - templates, format instructions, temperature presets
- `providers.py` - OpenAI / Gemini wrappers
- `app.py`       - CLI, input handling, output formatting

## Ideas to extend
- Streamlit/Flask UI
- Streaming responses
- Prompt history and favorites
- Unit tests for `format_output`
