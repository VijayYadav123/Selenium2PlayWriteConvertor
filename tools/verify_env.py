import sys
import javalang
import fastapi
import pydantic

def check_env():
    print(f"Python Version: {sys.version}")
    print(f"Javalang Version: {javalang.__version__ if hasattr(javalang, '__version__') else 'Installed'}")
    print(f"FastAPI Version: {fastapi.__version__}")
    print(f"Pydantic Version: {pydantic.VERSION}")
    print("Environment Verification: PASS")

if __name__ == "__main__":
    check_env()
