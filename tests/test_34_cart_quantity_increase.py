from pages.products_page import ProductsPage
from pages.product_detail_page import ProductDetailPage
from pages.cart_page import CartPage


def test_cart_quantity_increase_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()

    detail = ProductDetailPage(driver)
    detail.click_add_to_cart()

    cart = CartPage(driver)
    cart.open()
    cart.click_increase_qty()
    assert cart.get_quantity() == "2"


def test_cart_quantity_increase_negative(driver):
    cart = CartPage(driver)
    cart.open()
    assert not cart.has_checkout_button()
