from pages.products_page import ProductsPage
from pages.product_detail_page import ProductDetailPage

# Total scenario: 3

# Scenario 01: Product card click
def test_01_product_card_click_positive(driver):
    page = ProductsPage(driver)
    page.open()
    page.click_first_product()
    assert "/product/" in driver.current_url

def test_01_product_card_click_negative(driver):
    driver.get("https://storedemo.testdino.com/product/nonexistent-product-xyz")
    detail = ProductDetailPage(driver)
    assert not detail.has_add_to_cart_button()


# Scenario 02: Buy Now button
def test_02_buy_now_button_positive(driver):
    page = ProductsPage(driver)
    page.open()
    page.click_first_product()
    detail = ProductDetailPage(driver)
    detail.click_buy_now()
    assert "/cart" in driver.current_url or "/login" in driver.current_url

def test_02_buy_now_button_negative(driver):
    detail = ProductDetailPage(driver)
    driver.get("https://storedemo.testdino.com/products")
    assert not detail.has_buy_now_button()


# Scenario 03: Product URL case-sensitive
def test_03_product_url_case_sensitive_positive(driver):
    page = ProductsPage(driver)
    page.open()
    page.click_product_by_name("Rode NT1-A")
    detail = ProductDetailPage(driver)
    assert detail.has_add_to_cart_button()

def test_03_product_url_case_sensitive_negative(driver):
    driver.get("https://storedemo.testdino.com/product/RODE-NT1-A")
    detail = ProductDetailPage(driver)
    assert not detail.has_add_to_cart_button()
