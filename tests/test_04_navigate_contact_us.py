from pages.home_page import HomePage


def test_navigate_contact_us_positive(driver):
    page = HomePage(driver)
    page.open()
    page.click_nav_link("Contact Us")
    assert driver.current_url == "https://storedemo.testdino.com/contact-us"


def test_navigate_contact_us_negative(driver):
    from pages.base_page import BasePage
    driver.get("https://storedemo.testdino.com/contact")
    assert BasePage(driver).is_text_present("Page not found")
