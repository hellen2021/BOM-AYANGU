import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from conftest import BASE_URL, EMAIL, PASSWORD
from pages.login_page import LoginPage
from pages.home_page import HomePage

'''@pytest.fixture
def setup():
    options = Options()
    options.add_argument("--ignore-certificate-errors")
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    driver.get(BASE_URL)
    yield driver
    driver.quit()'''

def test_user_can_login(setup):
    driver = setup
    login_page = LoginPage(driver)
    home_page = HomePage(driver)

    # Step 1: Login
    login_page.login(EMAIL, PASSWORD)

    # Step 2: Assert that dashboard is loaded
    assert home_page.is_logo_displayed(), "❌ Logo not visible after login."
    #assert home_page.is_dashboard_loaded(), "❌ Dashboard not loaded after login."

    print("✅ User successfully logged in")
