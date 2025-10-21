
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("file:///app/index.html")

        # Take a screenshot of the hub page
        page.screenshot(path="jules-scratch/verification/hub_page.png")

        # Go to the character creator, create a character, and take a screenshot
        page.click("#goto-char-creator")
        page.fill("#cc-name", "Test Companion")
        page.fill("#cc-personality", "curious and friendly")
        page.fill("#cc-description", "a test companion with a simple design")
        page.click("#create-companion-btn")

        # Go to the memory logs page and take a screenshot
        page.click("#goto-status-page")
        page.screenshot(path="jules-scratch/verification/memory_logs_page.png")

        browser.close()

run()
