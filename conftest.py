# conftest.py
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import os


BASE_URL = "https://bomayangu.pesaflow.com/"
EMAIL = 25496485
PASSWORD = "Passw0rd?"
NUMBER = 2


@pytest.fixture
def setup():
    options = Options()
    options.add_argument("--ignore-certificate-errors")
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    driver.get(BASE_URL)
    yield driver
    driver.quit()



BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEST_DATA_DIR = os.path.join(BASE_DIR, "test_data")

PASSPORT_PHOTO = os.path.join(TEST_DATA_DIR, "testimage.jpg")
KRA_PIN = os.path.join(TEST_DATA_DIR, "sample_document.pdf")
TAX_COMPLIANCE = os.path.join(TEST_DATA_DIR, "sample_document.pdf")
PWD_CERTIFICATE = os.path.join(TEST_DATA_DIR, "sample_document.png")
TAX_RETURN = os.path.join(TEST_DATA_DIR,"sample_document.pdf")
BANK_UPLOAD = os.path.join(TEST_DATA_DIR,"sample_document.pdf")

