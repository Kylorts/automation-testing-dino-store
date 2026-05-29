from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    NAV_TESTIDS = {
        "Home": "header-menu-home",
        "About Us": "header-menu-about-us",
        "Contact Us": "header-menu-contact-us",
        "All Products": "header-menu-all-products",
    }

    def open(self):
        self.driver.get(self.BASE_URL)

    def get_title(self):
        return self.driver.title

    def click_nav_link(self, text):
        testid = self.NAV_TESTIDS.get(text)
        self.click(By.XPATH, f"//*[@data-testid='{testid}']")

    def click_cart_icon(self):
        self.click(By.XPATH, "//*[@data-testid='header-cart-icon']")

    def is_cart_drawer_open(self):
        return self.is_present(By.XPATH, "//*[@data-testid='cart-drawer']")

    def click_shop_now(self):
        self.click(By.XPATH, "//*[@data-testid='hero-shop-now']")

    def has_shop_now_button(self):
        return self.is_present(By.XPATH, "//*[@data-testid='hero-shop-now']")

    def click_first_category(self):
        self.click(By.XPATH, "(//*[contains(@data-testid,'category-explore-more')])[1]")

    def enter_email(self, email):
        field = self.find(By.XPATH, "//*[@data-testid='email-input']")
        field.clear()
        field.send_keys(email)

    def get_email_value(self):
        return self.find(By.XPATH, "//*[@data-testid='email-input']").get_attribute("value")

    def click_subscribe(self):
        self.click(By.XPATH, "//*[@data-testid='subscribe-button']")

    def has_faq_section(self):
        return self.is_text_present("Frequently Asked Questions")

    def click_footer_link(self, text):
        footer_testids = {
            "Home": "footer-home",
            "About Us": "footer-about-us",
            "Contact Us": "footer-contact-us",
            "All Products": "footer-all-products",
        }
        testid = footer_testids.get(text)
        self.click(By.XPATH, f"//*[@data-testid='{testid}']")

    def get_cart_badge(self):
        elements = self.driver.find_elements(By.XPATH, "//*[@data-testid='header-cart-count']")
        return elements[0].text.strip() if elements else ""
