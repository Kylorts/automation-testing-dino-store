from pages.contact_page import ContactPage


def test_contact_special_chars_positive(driver):
    page = ContactPage(driver)
    page.open()
    page.fill_form("John", "Doe", "Normal Subject", "Normal message")
    assert page.get_first_name_value() == "John"


def test_contact_special_chars_negative(driver):
    page = ContactPage(driver)
    page.open()
    page.fill_form("<script>alert(1)</script>", "Doe", "Subject", "Message")
    value = driver.execute_script(
        "return document.querySelector('input[name=\"firstName\"]').value"
    )
    assert "<script>" in value or value == ""
