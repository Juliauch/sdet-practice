
import re

from playwright.sync_api import Page, expect


# Page.goto(url="https://the-internet.herokuapp.com/login")
# Page.get_by_label("username").fill("tomsmith")
# Page.get_by_label("password").fill("SuperSecretPassword!")
# Page.get_by_role("button", type="submit").click()
# expect(Page.locator("/div[@id='content']")).to_contain_text("Welcome to the Secure Area. When you are done click logout below.")

def test_login_success(page: Page):
    # Arrange
    page.goto("https://the-internet.herokuapp.com/login")

    # Act
    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")
    page.get_by_role("button", name="Login").click()

    # Assert
    expect(page).to_have_url(re.compile(r".*/secure"))
    expect(page.get_by_text("Welcome to the Secure Area")).to_be_visible()