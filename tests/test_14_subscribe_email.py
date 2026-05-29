from pages.home_page import HomePage


def test_subscribe_email_positive(driver):
    page = HomePage(driver)
    page.open()
    page.enter_email("test@example.com")
    assert page.get_email_value() == "test@example.com"


def test_subscribe_email_negative(driver):
    page = HomePage(driver)
    page.open()
    current_url = driver.current_url
    page.click_subscribe()
    assert driver.current_url == current_url
