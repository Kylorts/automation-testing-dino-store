from pages.products_page import ProductsPage
from pages.product_detail_page import ProductDetailPage
from pages.cart_page import CartPage


def test_cart_delete_multiple_items_positive(driver):
    products = ProductsPage(driver)

    products.open()
    products.click_product_by_index(1)
    ProductDetailPage(driver).click_add_to_cart()

    products.open()
    products.click_product_by_index(2)
    ProductDetailPage(driver).click_add_to_cart()

    cart = CartPage(driver)
    cart.open()
    cart.click_remove_item()
    assert not cart.has_empty_message()


def test_cart_delete_multiple_items_negative(driver):
    products = ProductsPage(driver)

    products.open()
    products.click_product_by_index(1)
    ProductDetailPage(driver).click_add_to_cart()

    products.open()
    products.click_product_by_index(2)
    ProductDetailPage(driver).click_add_to_cart()

    cart = CartPage(driver)
    cart.open()
    cart.click_remove_item()
    cart.click_remove_item()
    assert cart.has_empty_message()
