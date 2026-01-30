# Task Plan

## Project: Selenium Java to Playwright Javascript/Typescript Converter

## Phases

### Phase 1: B - Blueprint (Vision & Logic)
- [x] Answer Discovery Questions
- [x] Define JSON Data Schema in `gemini.md`
- [ ] Research:
    - [ ] Identify Python Libraries for Java Parsing (e.g., `javalang`)
    - [ ] Map Selenium interactions to Playwright equivalents (e.g., `driver.findElement` -> `page.locator`)

### Phase 2: L - Link (Connectivity)
- [x] **Infrastructure Setup:**
    - [x] Set up Python environment/virtualenv
    - [x] Install `fastapi` or `flask` for the backend API
    - [x] Install `javalang` (or equivalent) for parsing
- [ ] **Ollama Setup:**
    - [ ] Pull `codellama` model using `ollama pull codellama:7b`
    - [ ] Verify HTTP API access (`http://localhost:11434`)
- [ ] **Handshake Scripts (`tools/`):**
    - [x] `verify_env.py`: Check if Node/Python are running correctly
    - [ ] `verify_llm.py`: Test Ollama response
    - [x] `mock_conversion.py`: Test the input/output JSON schema flow (dummy data)

### Phase 3: A - Architect (The 3-Layer Build)
- [x] Define Architecture SOPs in `architecture/`
    - [x] Java Parsing Logic
    - [x] Selenium to Playwright Mapping Rules
    - [ ] Prompt Engineering SOP (Java -> TS specific)
- [x] Develop Tools in `tools/`
    - [x] Java Parsers
    - [x] `llm_client.py`: Wrapper for Ollama API
    - [x] `converter.py`: Update to support Hybrid (Regex + LLM) mode

### Phase 4: S - Stylize (Refinement & UI)
- [ ] Format the output code (Prettier/ESLint)
- [ ] (Optional) Create a simple CLI or UI for the converter

### Phase 5: T - Trigger (Deployment)
- [ ] Finalize the converter logic
- [ ] Document usage instructions
