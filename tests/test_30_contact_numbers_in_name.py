from pages.contact_page import ContactPage


def test_contact_numbers_in_name_positive(driver):
    page = ContactPage(driver)
    page.open()
    page.fill_form("John", "Doe", "Subject", "Message")
    assert page.get_first_name_value() == "John"


def test_contact_numbers_in_name_negative(driver):
    page = ContactPage(driver)
    page.open()
    page.fill_form("12345", "Doe", "Subject", "Message")
    value = driver.execute_script(
        "return document.querySelector('input[name=\"firstName\"]').value"
    )
    assert value == "12345"
