from pages.cart_page import CartPage
from pages.home_page import HomePage


def test_cart_empty_message_positive(driver):
    page = CartPage(driver)
    page.open()
    assert page.has_empty_message()


def test_cart_empty_message_negative(driver):
    page = HomePage(driver)
    page.open()
    assert not page.is_text_present("Your cart is empty")
