# Selenium to Playwright Converter (B.L.A.S.T.)

## Overview
An intelligent agentic tool to convert Selenium (Java) test scripts into Playwright (TypeScript) using a Hybrid architecture (Regex + Local LLM).

## Features
- **Hybrid Engine**: Uses Deterministic Regex for speed and structure, and `codellama` (via Ollama) for complex logic translation.
- **Web UI**: Modern interface to paste code and see results instantly.
- **SOP-Driven**: Follows strict architectural mapping rules defined in `architecture/`.

## Prerequisites
- Python 3.10+
- Node.js (for Playwright output validation, optional)
- [Ollama](https://ollama.com/) with `deepseek-coder:1.3b` model pulled.

## Setup
1. **Install Dependencies**:
   ```bash
   python -m pip install -r requirements.txt
   ```
   *(Note: `javalang`, `fastapi`, `uvicorn`, `requests`)*

2. **Start Ollama**:
   Ensure Ollama is running in the background.
   ```bash
   ollama serve
   ```

3. **Run the Converter**:
   ```bash
   python -m tools.main
   ```

4. **Access UI**:
   Open [http://localhost:8000](http://localhost:8000).

## Architecture
- `tools/parser.py`: Java AST parser.
- `tools/converter.py`: Hybrid transpiler logic.
- `tools/llm_client.py`: Interface to Ollama.
- `frontend/`: HTML/JS/CSS source.
