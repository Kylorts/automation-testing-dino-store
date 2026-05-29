from pages.home_page import HomePage


def test_load_homepage_positive(driver):
    page = HomePage(driver)
    page.open()
    assert page.get_title() == "TestDino Demo Store - Premium Electronics & Gadgets Online"


def test_load_homepage_negative(driver):
    driver.get("https://storedemo.testdino.com/nonexistent-page")
    assert driver.title != "TestDino | Demo Store"
