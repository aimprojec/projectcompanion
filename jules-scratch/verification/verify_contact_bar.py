
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("file:///app/index.html")

        # Name the companions
        for i in range(5):
            page.fill(f"#name-input-{i}", f"Companion {i+1}")

        page.click("#start-button")

        # Click on the third companion in the contact list
        page.click("#contact-list > div:nth-child(3)")

        page.screenshot(path="jules-scratch/verification/verification.png")
        browser.close()

run()
