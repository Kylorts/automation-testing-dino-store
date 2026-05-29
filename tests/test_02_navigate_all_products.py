from pages.home_page import HomePage


def test_navigate_all_products_positive(driver):
    page = HomePage(driver)
    page.open()
    page.click_nav_link("All Products")
    assert driver.current_url == "https://storedemo.testdino.com/products"


def test_navigate_all_products_negative(driver):
    from pages.base_page import BasePage
    driver.get("https://storedemo.testdino.com/products-wrong")
    assert BasePage(driver).is_text_present("Page not found")
