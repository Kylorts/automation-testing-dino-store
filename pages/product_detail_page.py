from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductDetailPage(BasePage):
    def open_via_products(self, product_name):
        self.driver.get(f"{self.BASE_URL}/products")
        self.click(By.XPATH, f"//a[contains(@href,'/product/') and .//*[contains(text(),'{product_name}')]]")

    def get_product_name(self):
        return self.find(By.XPATH, "//h1").text

    def get_product_price(self):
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

    def click_add_to_cart(self):
        self.click(By.XPATH, "//button[text()='ADD TO CART']")

    def click_buy_now(self):
        self.click(By.XPATH, "//button[text()='BUY NOW']")

    def has_add_to_cart_button(self):
        return self.is_present(By.XPATH, "//button[text()='ADD TO CART']")

    def has_buy_now_button(self):
        return self.is_present(By.XPATH, "//button[text()='BUY NOW']")
