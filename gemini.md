# Project Constitution (gemini.md)

## Data Schemas

### Input Payload
```json
{
  "source_code": "String (The raw Selenium Java code)",
  "target_language": "String (Enum: 'typescript' | 'javascript')",
  "options": {
    "use_pom": "Boolean (Default: true)",
    "keep_comments": "Boolean (Default: true)"
  }
}
```

### Output Payload
```json
{
  "status": "String (Enum: 'success' | 'error')",
  "converted_code": "String (The resulting Playwright code)",
  "file_path": "String (Absolute path to the saved file)",
  "conversion_logs": ["String (Step-by-step logs of the process)"]
}
```

## Behavioral Rules
1.  **Completeness:** Convert ALL code provided. Do not stub unless absolutely necessary.
2.  **Architecture:** Enforce Page Object Model (POM) structure where applicable.
3.  **Preservation:** Retain original comments to aid in understanding.
4.  **Framework:** Target Playwright with TypeScript/JavaScript.
5.  **Input Source:** User inputs Java code via UI.
6.  **Output:** Display in UI and save to a new directory.
7.  **AI engine:** Use Local LLM (Ollama - deepseek-coder:1.3b) for logic translation and refinement.

## Architectural Invariants
- **Layer 1:** Architecture SOPs (`architecture/`) - The "How-To"
- **Layer 2:** Navigation - Decision Making (Enhanced by Local LLM)
- **Layer 3:** Tools (`tools/`) - Python Scripts + Ollama API
- **Hybrid Approach:** Use Regex/AST for structure, and LLM for complex logic logic.
- **Data-First:** No coding until Payload shape is confirmed.
- **Reliability:** Prioritize deterministic logic over probabilistic guesses.
