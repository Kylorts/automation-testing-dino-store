from pages.home_page import HomePage


def test_footer_link_positive(driver):
    page = HomePage(driver)
    page.open()
    page.click_footer_link("Home")
    assert driver.current_url.rstrip("/") == "https://storedemo.testdino.com"


def test_footer_link_negative(driver):
    from pages.base_page import BasePage
    driver.get("https://storedemo.testdino.com/invalid-page-xyz")
    assert BasePage(driver).is_text_present("Page not found")
