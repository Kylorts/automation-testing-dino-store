from pages.home_page import HomePage


def test_navigate_cart_positive(driver):
    page = HomePage(driver)
    page.open()
    page.click_cart_icon()
    assert page.is_cart_drawer_open()


def test_navigate_cart_negative(driver):
    from pages.base_page import BasePage
    driver.get("https://storedemo.testdino.com/shopping-cart")
    assert BasePage(driver).is_text_present("Page not found")
