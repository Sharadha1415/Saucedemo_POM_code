from locators.locators import LoginLocators
from pages.base_page import BasePage
from utils import config

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver.get(config.URL)

    def login(self, username=config.USERNAME, password=config.PASSWORD):
        self.enter_text(LoginLocators.USERNAME, username)
        self.enter_text(LoginLocators.PASSWORD, password)
        self.click(LoginLocators.LOGIN_BUTTON)
