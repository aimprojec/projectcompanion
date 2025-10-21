
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("file:///app/index.html")
        page.select_option("select#image-model-selector", "gemini-1.5-flash-latest")
        page.screenshot(path="jules-scratch/verification/verification.png")
        browser.close()

run()
