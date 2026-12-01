import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_successful_login_and_logout(page: Page):
    login_page = LoginPage(page)
    login_page.navigate()

    login_page.login(username="tomsmith", password="SuperSecretPassword!")
    expect(login_page.flash_message).to_contain_text("You logged into a secure area!")

    login_page.logout()
    expect(login_page.flash_message).to_contain_text("You logged out of the secure area!")


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("wrong_user", "SuperSecretPassword!", "Your username is invalid!"),
        ("tomsmith", "wrong_password", "Your password is invalid!"),
        ("", "", "Your username is invalid!"),
    ],
)
def test_invalid_login_scenarios(
    page: Page,
    username: str,
    password: str,
    expected_error: str,
):
    login_page = LoginPage(page)
    login_page.navigate()

    login_page.login(username=username, password=password)
    expect(login_page.flash_message).to_contain_text(expected_error)
