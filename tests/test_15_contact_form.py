from pages.contact_page import ContactPage


def test_contact_form_positive(driver):
    page = ContactPage(driver)
    page.open()
    page.fill_form("John", "Doe", "Test Subject", "Test message content")
    assert page.get_first_name_value() == "John"


def test_contact_form_negative(driver):
    page = ContactPage(driver)
    page.open()
    current_url = driver.current_url
    page.submit()
    assert driver.current_url == current_url
