from pages.products_page import ProductsPage
from pages.product_detail_page import ProductDetailPage
from pages.cart_page import CartPage


def test_cart_badge_navbar_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()

    detail = ProductDetailPage(driver)
    detail.click_add_to_cart()

    cart = CartPage(driver)
    assert cart.get_cart_badge() == "1"


def test_cart_badge_navbar_negative(driver):
    cart = CartPage(driver)
    cart.open()
    assert cart.get_cart_badge() == ""
