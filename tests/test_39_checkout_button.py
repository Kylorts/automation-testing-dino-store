from pages.products_page import ProductsPage
from pages.product_detail_page import ProductDetailPage
from pages.cart_page import CartPage


def test_checkout_button_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()

    detail = ProductDetailPage(driver)
    detail.click_add_to_cart()

    cart = CartPage(driver)
    cart.open()
    assert cart.has_checkout_button()


def test_checkout_button_negative(driver):
    cart = CartPage(driver)
    cart.open()
    assert not cart.has_checkout_button()
