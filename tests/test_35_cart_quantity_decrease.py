from pages.products_page import ProductsPage
from pages.product_detail_page import ProductDetailPage
from pages.cart_page import CartPage


def test_cart_quantity_decrease_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()

    detail = ProductDetailPage(driver)
    detail.click_add_to_cart()

    cart = CartPage(driver)
    cart.open()
    cart.click_increase_qty()
    cart.click_decrease_qty()
    assert cart.get_quantity() == "1"


def test_cart_quantity_decrease_negative(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()

    detail = ProductDetailPage(driver)
    detail.click_add_to_cart()

    cart = CartPage(driver)
    cart.open()
    assert cart.is_decrease_disabled()
