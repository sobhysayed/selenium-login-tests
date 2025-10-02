from selenium.webdriver.common.by import By

class LoginPage:
    URL = "https://practicetestautomation.com/practice-test-login/"
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    SUBMIT_BUTTON = (By.ID, "submit")
    LOGOUT_BUTTON = (By.XPATH, "//a[text()='Log out']")
    SUCCESS_TEXT = (By.TAG_NAME, "h1")
    ERROR_MESSAGE = (By.ID, "error")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    def login(self, username, password):
        self.driver.find_element(*self.USERNAME_INPUT).send_keys(username)
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)
        self.driver.find_element(*self.SUBMIT_BUTTON).click()

    def get_success_message(self):
        return self.driver.find_element(*self.SUCCESS_TEXT).text

    def get_error_message(self):
        return self.driver.find_element(*self.ERROR_MESSAGE).text

    def is_logout_button_displayed(self):
        return self.driver.find_element(*self.LOGOUT_BUTTON).is_displayed()