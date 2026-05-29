from pages.cart_page import CartPage


def test_continue_shopping_positive(driver):
    page = CartPage(driver)
    page.open()
    page.click_continue_shopping()
    assert driver.current_url == "https://storedemo.testdino.com/products"


def test_continue_shopping_negative(driver):
    page = CartPage(driver)
    driver.get("https://storedemo.testdino.com/")
    assert not page.has_continue_shopping_button()
