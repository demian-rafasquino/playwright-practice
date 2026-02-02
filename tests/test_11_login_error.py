from playwright.sync_api import sync_playwright

def test_11_login_error():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless = False)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/login")

        page.locator("#username").fill("wrong")#Here it says “Find the element whose id is username.”. the # is a CSS selector for id.It's like the find_element_by_id in selenium but faster and more powerful.
        page.locator("#password").fill("wrong ") #Find the element whose id is password and fill it with "wrong". Again, the # indicates it's an id selector.
        page.locator("button[type='submit']").click() #Find the button element whose type attribute is "submit" and click it
        msg = page.locator("#flash").inner_text() #Find the element whose id is flash and get its inner text
        assert "Your username is invalid!" in msg

        browser.close()