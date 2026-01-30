from tools.parser import JavaParser
from tools.llm_client import query_llm
import re

class JavaToPlaywrightConverter:
    def __init__(self):
        self.parser = JavaParser()

    def _generate_prompt(self, java_code):
        return f"""
You are an expert Test Automation Engineer. Convert the following Selenium Java code to Playwright TypeScript using the `@playwright/test` framework.

**Rules:**
1. Use `page.locator(...)` instead of `driver.findElement`.
2. Use `await expect(...)` for assertions.
3. Use `await page.goto(...)` for navigation.
4. Use `test('test name', async ({{ page }}) => {{ ... }})` structure for test cases.
5. Keep the Page Object Model data structure if present.
6. Return ONLY the TypeScript code, no markdown, no explanation, no other libraries (like Puppeteer).

**Input (Java):**
{java_code}

**Output (Playwright TS):**
"""

    def convert_snippet(self, java_code, use_llm=True):
        # 1. Parse (Validation only)
        tree = self.parser.parse_code(java_code)
        if isinstance(tree, dict) and "error" in tree:
           # Fallback, just try to convert anyway if it's a snippet
           pass

        # 2. Hybrid Decision
        # If code is short/simple -> Regex (Faster)
        # If code is complex -> LLM (Smarter)
        
        # For this phase 3, let's prioritize LLM if requested
        if use_llm:
            prompt = self._generate_prompt(java_code)
            llm_response = query_llm(prompt)
            
            # Clean up response (remove markdown ```ts etc)
            clean_code = llm_response.replace("```typescript", "").replace("```ts", "").replace("```", "").strip()
            return clean_code

        # 3. Fallback to Regex (Original Logic)
        converted_lines = []
        lines = java_code.split('\n')
        
        for line in lines:
            stripped = line.strip()
            # Basic Regex mappings based on SOP
            
            # Navigate
            if "driver.get(" in stripped:
                match = re.search(r'driver\.get\((.*)\)', stripped)
                if match:
                    url = match.group(1)
                    converted_lines.append(f"    await page.goto({url});")
                    continue
            
            # Locator + Action
            current_line = stripped
            current_line = re.sub(r'By\.id\("([^"]+)"\)', r'"#\1"', current_line)
            current_line = re.sub(r"By\.id\('([^']+)'\)", r"'#\1'", current_line)
            current_line = re.sub(r'driver\.findElement\((.*)\)', r'page.locator(\1)', current_line)
            
            if ".click()" in current_line:
                current_line = "await " + current_line
                
            if ".sendKeys(" in current_line:
                current_line = current_line.replace(".sendKeys", ".fill")
                current_line = "await " + current_line

            if "Assert.assertEquals" in current_line:
                 current_line = re.sub(r'Assert\.assertEquals\((.*), (.*)\)', r'expect(\1).toBe(\2)', current_line)

            converted_lines.append(f"    {current_line}")

        output =  "import { test, expect } from '@playwright/test';\n\n"
        output += "test('Converted Test', async ({ page }) => {\n"
        output += "\n".join(converted_lines)
        output += "\n});"
        
        return output

if __name__ == "__main__":
    import sys
    converter = JavaToPlaywrightConverter()
    
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        with open(file_path, 'r') as f:
            code = f.read()
        print(f"--- Converting {file_path} ---\n")
        print(converter.convert_snippet(code, use_llm=True))
    else:
        code = 'driver.get("https://example.com");\ndriver.findElement(By.id("login")).click();'
        print(converter.convert_snippet(code, use_llm=True))

