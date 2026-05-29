from pages.home_page import HomePage
from pages.products_page import ProductsPage


def test_category_click_positive(driver):
    page = HomePage(driver)
    page.open()
    page.click_first_category()
    assert driver.current_url == "https://storedemo.testdino.com/products"


def test_category_click_negative(driver):
    driver.get("https://storedemo.testdino.com/category/nonexistent")
    assert not ProductsPage(driver).has_prices()
