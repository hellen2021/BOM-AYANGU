from pages.base_page import BasePage
from locators.locators import LoginPageLocators

class LoginPage(BasePage):
    def login(self, email, password):
        self.type(LoginPageLocators.EMAIL_INPUT, email)
        self.type(LoginPageLocators.PASSWORD_INPUT, password)
        self.click(LoginPageLocators.LOGIN_BUTTON)
        self.click(LoginPageLocators.PROCEED_BUTTON)
