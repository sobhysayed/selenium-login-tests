from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
import time


@pytest.fixture
def browser():
    driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_valid_login(browser):
    browser.get("https://practicetestautomation.com/practice-test-login/")

    # Enter username and password
    browser.find_element(By.ID, "username").send_keys("student")
    browser.find_element(By.ID, "password").send_keys("Password123")

    # Click login
    browser.find_element(By.ID, "submit").click()
    time.sleep(2)

    # Verify success
    assert "Logged In Successfully" in browser.page_source


def test_invalid_login(browser):
    browser.get("https://practicetestautomation.com/practice-test-login/")

    # Wrong username
    browser.find_element(By.ID, "username").send_keys("wrongUser")
    browser.find_element(By.ID, "password").send_keys("wrongPass")

    browser.find_element(By.ID, "submit").click()
    time.sleep(2)

    #  Verify error message
    error_msg = browser.find_element(By.ID, "error").text
    assert "Your username is invalid!" in error_msg