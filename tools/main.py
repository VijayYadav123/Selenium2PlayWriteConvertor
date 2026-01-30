from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from tools.converter import JavaToPlaywrightConverter
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ConversionRequest(BaseModel):
    source_code: str
    target_language: str
    options: dict = {}

class ConversionResponse(BaseModel):
    status: str
    converted_code: str
    logs: list

converter = JavaToPlaywrightConverter()

@app.post("/convert", response_model=ConversionResponse)
async def convert_code(request: ConversionRequest):
    try:
        # In a real scenario, we'd log steps
        logs = ["Received request..."]
        
        use_llm = request.options.get("use_llm", False)
        logs.append(f"Mode: {'AI Agent (Ollama)' if use_llm else 'Regex (Deterministic)'}")
        
        result_code = converter.convert_snippet(request.source_code, use_llm=use_llm)
        
        logs.append("Conversion complete.")
        
        return {
            "status": "success",
            "converted_code": result_code,
            "logs": logs
        }
    except Exception as e:
        import traceback
        return {
            "status": "error",
            "converted_code": "",
            "logs": [str(e), traceback.format_exc()]
        }

# Serve Frontend
if os.path.exists("frontend"):
    app.mount("/", StaticFiles(directory="frontend", html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
