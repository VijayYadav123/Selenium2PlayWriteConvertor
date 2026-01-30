# SOP 002: Selenium to Playwright Mapping Rules

## Principles
- **Direct Mapping**: Use Playwright's `locator` API as the primary replacement for `WebElement`.
- **Async/Await**: logic must convert synchronous Java calls to asynchronous JS/TS calls.
- **Smart Locators**: Convert generic `By` selectors to Playwright's CSS/Text/XPath engine.

## Mapping Table

### 1. Browser/Navigation
| Java | Playwright (TS) | Notes |
| :--- | :--- | :--- |
| `driver.get("url")` | `await page.goto("url")` | |
| `driver.navigate().to("url")` | `await page.goto("url")` | |
| `driver.getTitle()` | `await page.title()` | |
| `driver.getCurrentUrl()` | `await page.url()` | |
| `driver.close()` | `await page.close()` | |
| `driver.quit()` | `await browser.close()` | Context handling preferred |

### 2. Element Locators
| Java | Playwright (TS) | Notes |
| :--- | :--- | :--- |
| `driver.findElement(By.id("foo"))` | `page.locator("#foo")` | |
| `driver.findElement(By.cssSelector(".bar"))` | `page.locator(".bar")` | |
| `driver.findElement(By.xpath("//div"))` | `page.locator("//div")` | Playwright auto-detects XPath |
| `driver.findElement(By.name("baz"))` | `page.locator("[name='baz']")` | |
| `driver.findElement(By.className("cls"))` | `page.locator(".cls")` | |
| `driver.findElement(By.tagName("h1"))` | `page.locator("h1")` | |
| `driver.findElements(...)` | `page.locator(...)` | Use `.all()`, `.count()`, or `nth()` on the locator |

### 3. Interactions
| Java | Playwright (TS) | Notes |
| :--- | :--- | :--- |
| `element.click()` | `await locator.click()` | |
| `element.sendKeys("txt")` | `await locator.fill("txt")` | `fill` clears and types |
| `element.clear()` | `await locator.clear()` | `fill("")` is often equivalent |
| `element.getText()` | `await locator.textContent()` | Or `innerText()` |
| `element.getAttribute("href")` | `await locator.getAttribute("href")` | |
| `element.isDisplayed()` | `await locator.isVisible()` | |
| `element.isSelected()` | `await locator.isChecked()` | |

### 4. Assertions (TestNG/JUnit)
| Java | Playwright (Jest/Expect) | Notes |
| :--- | :--- | :--- |
| `Assert.assertEquals(act, exp)` | `expect(act).toBe(exp)` | |
| `Assert.assertTrue(cond)` | `expect(cond).toBeTruthy()` | |
| `Assert.assertFalse(cond)` | `expect(cond).toBeFalsy()` | |
| `element.isDisplayed()` mapping | `await expect(locator).toBeVisible()` | Preferred over `isVisible()` in assertions |

### 5. Structure (Page Object Model)
- **Java Class** -> **TS Class**
- **Fields (`@FindBy`)** -> **Constructor defined Locators** or **getters**.
- **Methods** -> **Async Methods**.

## Edge Cases
- **Explicit Waits**: `WebDriverWait` loops should be replaced by Playwright's auto-waiting or `expect` polling.
- **Frames**: `driver.switchTo().frame()` -> `page.frameLocator()`.
- **Alerts**: `driver.switchTo().alert()` -> `page.on('dialog', ...)` handler.
