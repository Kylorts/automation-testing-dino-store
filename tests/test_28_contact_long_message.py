from pages.contact_page import ContactPage


def test_contact_long_message_positive(driver):
    page = ContactPage(driver)
    page.open()
    page.fill_form("John", "Doe", "Subject", "Hello")
    assert page.get_first_name_value() == "John"


def test_contact_long_message_negative(driver):
    long_message = "A" * 500
    page = ContactPage(driver)
    page.open()
    page.fill_form("John", "Doe", "Subject", long_message)
    value = driver.execute_script(
        "return document.querySelector('textarea[name=\"message\"]').value"
    )
    assert len(value) > 0
