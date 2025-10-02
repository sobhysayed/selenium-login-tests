import pytest
from pages.login_page import LoginPage


def test_positive_login(driver):
    page = LoginPage(driver)
    page.open()
    page.login("student", "Password123")

    # Verify URL
    assert "logged-in-successfully" in driver.current_url

    # Verify success text
    success_text = page.get_success_message()
    assert "Logged In Successfully" in success_text

    # Verify logout button
    assert page.is_logout_button_displayed()


@pytest.mark.parametrize("username, password, expected_error", [
    ("incorrectUser", "Password123", "Your username is invalid!"),
    ("student", "incorrectPassword", "Your password is invalid!"),
])
def test_negative_logins(driver, username, password, expected_error):
    page = LoginPage(driver)
    page.open()
    page.login(username, password)

    # Verify error message
    error_message = page.get_error_message()
    assert expected_error in error_message
