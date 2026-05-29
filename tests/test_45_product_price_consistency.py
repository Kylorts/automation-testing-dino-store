import re
from pages.products_page import ProductsPage
from pages.product_detail_page import ProductDetailPage
from pages.cart_page import CartPage


def test_product_price_consistency_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()

    detail = ProductDetailPage(driver)
    detail_price = detail.get_product_price()
    detail.click_add_to_cart()

    cart = CartPage(driver)
    cart.open()
    cart_price = cart.get_item_price()

    assert re.sub(r'[^\d]', '', detail_price) == re.sub(r'[^\d]', '', cart_price)


def test_product_price_consistency_negative(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()

    detail = ProductDetailPage(driver)
    detail_price = detail.get_product_price()

    assert "$9999" not in detail_price
