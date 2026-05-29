from pages.home_page import HomePage
from pages.products_page import ProductsPage


def test_faq_section_positive(driver):
    page = HomePage(driver)
    page.open()
    assert page.has_faq_section()


def test_faq_section_negative(driver):
    page = ProductsPage(driver)
    page.open()
    assert not page.is_text_present("Frequently Asked Questions")
