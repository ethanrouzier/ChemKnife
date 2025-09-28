
# ChemKnife Flask App

Web interface (Flask) with multilingual support (FR/EN/ES/IT/DE) for:
- Translating NLP queries into **JSON plans** via LLM (Mistral cloud or local OpenAI-compatible endpoint).
- **Executing** plans server-side with offline executor (stoichiometry, simple isotopy, text/PDF ingestion).

## Quick Start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py  # http://localhost:8000
```

## Usage

1. Open `http://localhost:8000`
2. Choose mode:
   - **Local (OpenAI-compatible)**: `http://localhost:11434/v1/chat/completions`, `mistral` model (optional key).
   - **Cloud (Mistral)**: `https://api.mistral.ai/v1/chat/completions` + `MISTRAL_API_KEY` (or enter key in field).
3. Enter your query → `Generate plan`.
4. `Execute plan` to run offline execution (JSON results).
5. Download plan / results.

## Security & Safeguards

- Sensitive categories (synthesis procedures, scale-up, energetics) are **blocked** during execution.
- In cloud mode, API key is handled **server-side** (not exposed to frontend if not entered in browser).
- For production, configure environment variables/secrets and proxy if needed.

## Note

This repository contains a minimal copy of the `chemknife` package (runner, executors, mistral_bridge). You can instead install your existing version and remove this folder if preferred.
