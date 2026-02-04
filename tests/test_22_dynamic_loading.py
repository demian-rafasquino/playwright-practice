from playwright.sync_api import sync_playwright

def test_dynamic_loading():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless= False)
        page = browser.new_page()

        page.goto("https://the-internet.herokuapp.com/dynamic_loading/1")
        page.get_by_role("button", name="start").click()
        page.wait_for_selector("#finish",state="visible")#This says pause the test until the element with id finish is visible.

        text = page.locator("#finish h4").inner_text()#This means Find an <h4> element inside the element with id finish
        assert text == "Hello World!"
        browser.close()