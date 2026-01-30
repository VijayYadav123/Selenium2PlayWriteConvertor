# Findings

## Research & Discoveries
- **Java Parsing**: `javalang` library is the standard for parsing Java in Python.
- **Selenium to Playwright Mapping**:
    - `WebDriver` -> `Page`
    - `WebElement` -> `Locator`
    - `By.id("...")` -> `page.locator("#...")`
    - `By.xpath("...")` -> `page.locator("xpath=...")`
    - `click()` -> `click()`
    - `sendKeys()` -> `fill()`
    - `getText()` -> `textContent()`
    - Assertions need translation from TestNG/JUnit to Playwright `expect`.

## Constraints
- Python 3.13 is installed but `pip` command failed directly. Must use `python -m pip`.
- **Hardware Constraint**: User system has limited available RAM (~3.2GB free). `codellama:7b` (3.8GB) caused OOM.
  - **Solution**: Switched to `deepseek-coder:1.3b` (776MB).

