from tools.llm_client import query_llm

def verify_llm_setup():
    print("Verifying Ollama Connection...")
    response = query_llm("Respond with 'OK'", model="codellama:7b")
    
    if "Error" in response:
        print(f"FAIL: {response}")
    else:
        print(f"PASS: Received response -> {response.strip()[:50]}...")

if __name__ == "__main__":
    verify_llm_setup()
