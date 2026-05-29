from pages.products_page import ProductsPage
from pages.product_detail_page import ProductDetailPage
from pages.cart_page import CartPage


def test_cart_localstorage_clear_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()

    detail = ProductDetailPage(driver)
    detail.click_add_to_cart()

    cart = CartPage(driver)
    cart.open()
    assert not cart.has_empty_message()


def test_cart_localstorage_clear_negative(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()

    detail = ProductDetailPage(driver)
    detail.click_add_to_cart()

    driver.execute_script("localStorage.clear()")

    cart = CartPage(driver)
    cart.open()
    assert cart.has_empty_message()
