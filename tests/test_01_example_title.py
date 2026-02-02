from playwright.sync_api import sync_playwright#


def test_example_title():#“Define a function that pytest will run as a test.”
    with sync_playwright() as p:
        #first part says create a playwright controller, use it and clean it up after use.
        #The second part, "as p", means that the controller will be accessible via the variable p. so when I type "p.chromium.launch", I'm using the controller to launch a chromium browser.
        browser = p.chromium.launch(headless=False)#Launch the browser in non-headless mode
        
        page = browser.new_page()#Open a new tab  in the browser
        page.goto("https://example.com")#Navigate to example.com
        assert "Example Domain" in page.title()#Fail the test if the title does not contain ‘Example Domain’.
        browser.close()#close the browser after the test is done

