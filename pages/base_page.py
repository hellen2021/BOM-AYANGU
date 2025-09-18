from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException
import time
import os

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 60)  # default wait time

    # ✅ Click on an element
    # but for instance swhere we need scrolling use the function below for scroll and click
    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    # for pages that require scrolling
    '''def scroll_and_click(self, locator, retries=3):
        for attempt in range(retries):
            try:
                element = self.wait.until(EC.presence_of_element_located(locator))
                # 👇 force scroll before clicking
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
                element = self.wait.until(EC.element_to_be_clickable(locator))
                element.click()
                return
            except StaleElementReferenceException:
                if attempt < retries - 1:
                    time.sleep(1)  # small wait before retry
                    continue
                else:
                    raise'''

    def scroll_and_click(self, locator, retries=3):
        for attempt in range(retries):
            try:
                # Scroll to bottom before locating
                self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                element = self.wait.until(EC.element_to_be_clickable(locator))
                element.click()
                return
            except (StaleElementReferenceException, TimeoutException):
                if attempt < retries - 1:
                    time.sleep(2)
                    continue
                else:
                    # Final fallback: force JS click
                    element = self.driver.find_element(*locator)
                    self.driver.execute_script("arguments[0].click();", element)
                    return


    # ✅ Type text into an input field
    def type(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    # ✅ Check if element is visible
    def is_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()

    # ✅ Get text from element
    def get_text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    # ✅ Get page title
    def get_title(self):
        return self.driver.title

    def upload_file(self, locator, file_path: str):
        """Generic method to upload any document."""
        absolute_path = os.path.abspath(file_path)
        self.type(locator, absolute_path)
