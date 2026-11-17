from playwright.sync_api import expect, sync_playwright

def test_can_login_with_standard(page):
    # Navigate to Sauce Demo
    page.goto("https://www.saucedemo.com/")

    # Fill in the username and password fields
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.locator("#login-button").click()

    #verify that the URL is correct after login
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")