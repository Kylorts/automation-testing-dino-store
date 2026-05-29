from pages.contact_page import ContactPage


def test_contact_min_input_positive(driver):
    page = ContactPage(driver)
    page.open()
    page.fill_form("J", "D", "S", "M")
    assert page.get_first_name_value() == "J"


def test_contact_min_input_negative(driver):
    page = ContactPage(driver)
    page.open()
    current_url = driver.current_url
    page.submit()
    assert driver.current_url == current_url
