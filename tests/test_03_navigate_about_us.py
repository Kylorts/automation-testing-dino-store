from pages.home_page import HomePage


def test_navigate_about_us_positive(driver):
    page = HomePage(driver)
    page.open()
    page.click_nav_link("About Us")
    assert driver.current_url == "https://storedemo.testdino.com/about-us"


def test_navigate_about_us_negative(driver):
    from pages.base_page import BasePage
    driver.get("https://storedemo.testdino.com/about")
    assert BasePage(driver).is_text_present("Page not found")
