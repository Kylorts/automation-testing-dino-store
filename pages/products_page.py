from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductsPage(BasePage):
    URL = "https://storedemo.testdino.com/products"

    def open(self):
        self.driver.get(self.URL)

    def search(self, keyword):
        field = self.find(By.XPATH, "//input[@placeholder='Search products...']")
        field.clear()
        field.send_keys(keyword)

    def get_product_count_text(self):
        try:
            return self.find(By.XPATH, "//*[contains(text(),'Showing')]").text
        except Exception:
            return ""

    def click_first_product(self):
        self.click(By.XPATH, "(//a[contains(@href,'/product/')])[1]")

    def click_product_by_index(self, index):
        self.click(By.XPATH, f"(//a[contains(@href,'/product/')])[{index}]")

    def click_product_by_name(self, name):
        self.click(By.XPATH, f"//a[contains(@href,'/product/') and .//*[contains(text(),'{name}')]]")

    def has_product_name(self, name):
        return self.is_present(By.XPATH, f"//a[contains(@href,'/product/')]//*[contains(text(),'{name}')]")

    def has_prices(self):
        prices = self.driver.find_elements(By.XPATH, "//a[contains(@href,'/product/')]//*[contains(text(),'$')]")
        return len(prices) > 0

    def has_ratings(self):
        ratings = self.driver.find_elements(By.XPATH, "//a[contains(@href,'/product/')]//*[contains(text(),'(')]")
        return len(ratings) > 0

    def clear_search(self):
        field = self.find(By.XPATH, "//input[@placeholder='Search products...']")
        self.driver.execute_script(
            """
            var setter = Object.getOwnPropertyDescriptor(
                window.HTMLInputElement.prototype, 'value').set;
            setter.call(arguments[0], '');
            arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
            """,
            field
        )

    def get_visible_product_count(self):
        return len(self.driver.find_elements(By.XPATH, "//a[contains(@href,'/product/')]"))
