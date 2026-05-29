from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    URL = "https://storedemo.testdino.com/cart"

    def open(self):
        self.driver.get(self.URL)

    def has_empty_message(self):
        return self.is_present(By.XPATH, "//*[contains(text(),'Your cart is empty')]")

    def click_continue_shopping(self):
        self.click(By.XPATH, "//button[contains(text(),'Continue Shopping')]")

    def has_continue_shopping_button(self):
        return self.is_present(By.XPATH, "//button[contains(text(),'Continue Shopping')]")

    def has_item(self, name):
        return self.is_present(By.XPATH, f"//*[contains(text(),'{name}')]")

    def get_item_price(self):
        import re
        try:
            xpath = "//*[not(self::script) and not(self::style) and contains(text(),'$')]"
            self.wait.until(lambda d: d.find_elements(By.XPATH, xpath))
            for el in self.driver.find_elements(By.XPATH, xpath):
                txt = el.get_attribute("textContent").strip()
                if re.match(r'^\$[\d,]+', txt):
                    return txt
        except Exception:
            pass
        return ""

    def get_quantity(self):
        return self.find(By.XPATH, "//button[text()='-']/following-sibling::*[1]").text

    def click_increase_qty(self):
        self.click(By.XPATH, "//button[text()='+']")

    def click_decrease_qty(self):
        self.click(By.XPATH, "//button[text()='-']")

    def get_total(self):
        prices = self.driver.find_elements(By.XPATH, "//*[contains(text(),'$')]")
        return prices[-1].text if prices else ""

    def has_remove_button(self):
        return self.is_present(By.XPATH,
            "//*[contains(@data-testid,'remove') or contains(@data-testid,'delete') or contains(@data-testid,'trash')] | "
            "//button[contains(@aria-label,'emove') or contains(@aria-label,'elete') or contains(@title,'emove')] | "
            "//button[contains(normalize-space(),'Remove') or contains(normalize-space(),'Delete')]")

    def click_remove_item(self):
        self.click(By.XPATH,
            "//*[contains(@data-testid,'remove') or contains(@data-testid,'delete') or contains(@data-testid,'trash')] | "
            "//button[contains(@aria-label,'emove') or contains(@aria-label,'elete') or contains(@title,'emove')] | "
            "//button[contains(normalize-space(),'Remove') or contains(normalize-space(),'Delete')]")

    def is_decrease_disabled(self):
        buttons = self.driver.find_elements(By.XPATH, "//button[text()='-']")
        return len(buttons) == 0 or not buttons[0].is_enabled()

    def has_checkout_button(self):
        return self.is_present(By.XPATH,
            "//button[contains(normalize-space(),'Checkout') or contains(normalize-space(),'CHECKOUT')] | "
            "//a[contains(normalize-space(),'Checkout') or contains(normalize-space(),'CHECKOUT')]")

    def click_checkout(self):
        self.click(By.XPATH,
            "//button[contains(normalize-space(),'Checkout') or contains(normalize-space(),'CHECKOUT')] | "
            "//a[contains(normalize-space(),'Checkout') or contains(normalize-space(),'CHECKOUT')]")

    def get_cart_badge(self):
        elements = self.driver.find_elements(By.XPATH, "//*[@data-testid='header-cart-count']")
        return elements[0].text.strip() if elements else ""
