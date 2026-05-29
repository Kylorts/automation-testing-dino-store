from pages.products_page import ProductsPage
from pages.product_detail_page import ProductDetailPage


def test_product_url_case_sensitive_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_product_by_name("Rode NT1-A")

    detail = ProductDetailPage(driver)
    assert detail.has_add_to_cart_button()


def test_product_url_case_sensitive_negative(driver):
    driver.get("https://storedemo.testdino.com/product/RODE-NT1-A")
    detail = ProductDetailPage(driver)
    assert not detail.has_add_to_cart_button()
