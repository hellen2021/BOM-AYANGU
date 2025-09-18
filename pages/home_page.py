from pages.base_page import BasePage
from locators.locators import HomePageLocators

class HomePage(BasePage):
    def is_logo_displayed(self):
        return self.is_visible(HomePageLocators.LOGO)
