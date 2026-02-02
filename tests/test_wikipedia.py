from playwright.sync_api import sync_playwright

def test_wikipedia_search():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.wikipedia.org/")

        page.get_by_label("Search Wikipedia").fill("Software testing")
        page.get_by_role("button", name="Search").click()

        # Wait until the article page is loaded and the heading exists
        page.wait_for_selector("h1")
        print("Current title:", page.title())
        print("Current URL:", page.url)

        assert page.locator("h1").inner_text() == "Software testing"

        page.wait_for_timeout(2000)
        browser.close()
