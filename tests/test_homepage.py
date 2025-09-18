import pytest
from selenium import webdriver
from utils.config import BASE_URL
from pages.home_page import HomePage

@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(BASE_URL)
    yield driver
    driver.quit()

def test_boma_yangu_homepage_loads(setup):
    driver = setup
    home_page = HomePage(driver)

    # ✅ Assert page title
    assert "Boma Yangu" in home_page.get_title(), "❌ Home page title mismatch!"

    # ✅ Assert logo is visible
    assert home_page.is_logo_displayed(), "❌ Home page logo not displayed!"

    print("✅ Homepage loaded successfully and verified.")
