from playwright.sync_api import sync_playwright

def test_primo():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("https://demo.playwright.dev/todomvc")
        page.locator('.new-todo').fill("imparare playwright")
        page.locator('.new-todo').press("Enter")
        assert page.locator('.todo-list li').count() == 1
        browser.close()
