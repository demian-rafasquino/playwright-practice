from playwright.sync_api import sync_playwright

def test_dropdown_selection():
    with sync_playwright() as p:
        browser= p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://the-internet.herokuapp.com/dropdown")

        dropdown = page.locator("#dropdown")

        dropdown.select_option("1")
        assert dropdown.input_value() == "1"

        dropdown.select_option("2")
        assert dropdown.input_value() == "2"

        browser.close()
    