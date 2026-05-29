from pages.home_page import HomePage


def test_shop_now_button_positive(driver):
    page = HomePage(driver)
    page.open()
    page.click_shop_now()
    assert driver.current_url == "https://storedemo.testdino.com/products"


def test_shop_now_button_negative(driver):
    page = HomePage(driver)
    driver.get("https://storedemo.testdino.com/products")
    assert not page.has_shop_now_button()
