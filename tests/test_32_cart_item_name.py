from pages.products_page import ProductsPage
from pages.product_detail_page import ProductDetailPage
from pages.cart_page import CartPage


def test_cart_item_name_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_product_by_name("Rode NT1-A")

    detail = ProductDetailPage(driver)
    detail.click_add_to_cart()

    cart = CartPage(driver)
    cart.open()
    assert cart.has_item("Rode NT1-A")


def test_cart_item_name_negative(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_product_by_name("Rode NT1-A")

    detail = ProductDetailPage(driver)
    detail.click_add_to_cart()

    cart = CartPage(driver)
    cart.open()
    assert not cart.has_item("Dell XPS 13")
