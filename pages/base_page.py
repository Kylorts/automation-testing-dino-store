from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException


class BasePage:
    BASE_URL = "https://storedemo.testdino.com"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find(self, by, value):
        return self.wait.until(EC.presence_of_element_located((by, value)))

    def click(self, by, value):
        self.wait.until(EC.element_to_be_clickable((by, value))).click()

    def is_present(self, by, value):
        try:
            WebDriverWait(self.driver, 5).until(EC.presence_of_element_located((by, value)))
            return True
        except TimeoutException:
            return False

    def is_text_present(self, text):
        return self.is_present(By.XPATH, f"//*[contains(normalize-space(),'{text}')]")
