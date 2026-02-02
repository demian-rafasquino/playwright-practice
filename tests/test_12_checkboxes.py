from playwright.sync_api import sync_playwright

def test_12_checkboxes():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/checkboxes")
        boxes = page.locator("input[type='checkbox']")#This finds the elements "checkbox" on the page and stores them in the variable boxes.
        boxes.nth(0).check()#This checks the first checkbox (index 0).
        boxes.nth(1).uncheck()#This unchecks the second checkbox (index 1).
        assert boxes.nth(0).is_checked()#This asserts that the first checkbox is checked.
        assert not boxes.nth(1).is_checked()#This asserts that the second checkbox is not checked.
        browser.close()
        