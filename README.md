# 🚀 Selenium to Playwright Hybrid Converter (B.L.A.S.T.)

An intelligent, agentic tool designed to migrate Selenium Java tests to modern Playwright TypeScript using a hybrid deterministic and AI-driven approach.

---

## 📊 System Architecture

```mermaid
graph TD
    A[User Input: Selenium Java] --> B{Hybrid Engine}
    B -->|Simple Patterns| C[Deterministic Regex Mapper]
    B -->|Complex Logic| D[Local LLM Agent: Llama 3.2]
    
    C --> E[AST Reconstruction]
    D --> E
    
    E --> F[Playwright TypeScript Output]
    F --> G[Run in Demo Workspace]
    
    subgraph "Backend (FastAPI)"
        B
        C
        D
        E
    end
    
    subgraph "Frontend"
        H[Glassmorphism Dashboard]
    end
    
    H <--> A
    H <--> F
```

---

## ✨ Features

- **Hybrid Conversion Engine**: Combines the speed of regex-based mapping with the intelligence of Local LLM (`llama3.2`) for complex interactions and assertions.
- **B.L.A.S.T. Protocol**: Developed using the *Blueprint, Link, Architect, Stylize, Trigger* protocol for deterministic automation.
- **A.N.T. Architecture**: Clean separation between Architecture SOPs, Navigation logic, and Execution tools.
- **Premium Web UI**: A stunning midnight-themed glassmorphism dashboard for real-time conversion and logging.
- **Local & Private**: Processes everything locally via Ollama—no data leaves your machine.

---

## 🛠️ Technology Stack

- **Backend**: Python 3.13, FastAPI, Uvicorn
- **Parsing**: `javalang` (Java AST Parser)
- **AI Engine**: Ollama (`llama3.2:latest`)
- **Frontend**: Vanilla HTML5, CSS3 (Custom Design System), Javascript (ES6)

---

## 🚀 Quick Start

### 1. Prerequisites
- [Ollama](https://ollama.com/) installed and running.
- Python 3.10+ installed.

### 2. Setup LLM
Pull the optimized coding model:
```bash
ollama pull llama3.2
```

### 3. Install Dependencies
```bash
python -m pip install fastapi uvicorn javalang requests pydantic
```

### 4. Run the Application
```bash
python -m tools.main
```
Open **[http://localhost:8000](http://localhost:8000)** in your browser.

---

## 📂 Project Structure

- `tools/`: Core logic including the Hybrid Converter, AI Client, and AST Parser.
- `architecture/`: Standard Operating Procedures (SOPs) for Selenium-to-Playwright mapping.
- `frontend/`: The web dashboard source code.
- `gemini.md`: The "Project Constitution" containing data schemas and behavioral rules.

---

## 🧪 Verified Mappings

| Selenium (Java) | Playwright (TS) |
| :--- | :--- |
| `driver.get(url)` | `await page.goto(url)` |
| `findElement(By.id("..."))` | `page.locator("#...")` |
| `element.sendKeys("...")` | `await locator.fill("...")` |
| `Assert.assertTrue(...)` | `await expect(...).toBeTruthy()` |

---

Developed with ❤️ using the **B.L.A.S.T.** Master Protocol.
