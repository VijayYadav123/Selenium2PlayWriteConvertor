import requests
import json

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
MODEL = "llama3.2:latest"

def query_llm(prompt: str, model: str = MODEL):
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.2, # Low temperature for code
            "num_predict": 1024
        }
    }
    
    try:
        response = requests.post(OLLAMA_URL, json=payload)
        if response.status_code != 200:
            return f"Error: {response.status_code} - {response.text}"
        return response.json().get("response", "")
    except requests.exceptions.RequestException as e:
        return f"Error connecting to Ollama: {e}"

if __name__ == "__main__":
    # Test
    print("Sending test query to Ollama...")
    res = query_llm("Write a python one-liner to print hello world.")
    print(f"Ollama Says:\n{res}")
