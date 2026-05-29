from pages.products_page import ProductsPage
from pages.product_detail_page import ProductDetailPage


def test_buy_now_button_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()

    detail = ProductDetailPage(driver)
    detail.click_buy_now()
    assert "/cart" in driver.current_url or "/login" in driver.current_url


def test_buy_now_button_negative(driver):
    detail = ProductDetailPage(driver)
    driver.get("https://storedemo.testdino.com/products")
    assert not detail.has_buy_now_button()
