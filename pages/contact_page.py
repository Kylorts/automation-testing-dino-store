from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ContactPage(BasePage):
    URL = "https://storedemo.testdino.com/contact-us"

    def open(self):
        self.driver.get(self.URL)

    def fill_form(self, first_name, last_name, subject, message):
        self.find(By.XPATH, "//input[@name='firstName']").send_keys(first_name)
        self.find(By.XPATH, "//input[@name='lastName']").send_keys(last_name)
        self.find(By.XPATH, "//input[@name='subject']").send_keys(subject)
        self.find(By.XPATH, "//textarea[@name='message']").send_keys(message)

    def get_first_name_value(self):
        return self.find(By.XPATH, "//input[@name='firstName']").get_attribute("value")

    def submit(self):
        self.click(By.XPATH, "//button[@type='submit']")

    def is_on_contact_page(self):
        return "contact-us" in self.driver.current_url
