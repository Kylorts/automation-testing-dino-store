from pages.products_page import ProductsPage
from pages.product_detail_page import ProductDetailPage
from pages.cart_page import CartPage


def test_cart_order_summary_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_product_by_name("Rode NT1-A")

    detail = ProductDetailPage(driver)
    detail.click_add_to_cart()

    cart = CartPage(driver)
    cart.open()
    assert cart.is_text_present("Order Summary")
    assert cart.is_text_present("Free")


def test_cart_order_summary_negative(driver):
    cart = CartPage(driver)
    cart.open()
    assert not cart.is_text_present("Order Summary")
