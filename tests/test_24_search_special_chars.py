from pages.products_page import ProductsPage


def test_search_special_chars_positive(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("GoPro")
    assert page.has_product_name("GoPro")


def test_search_special_chars_negative(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("@#$%")
    assert not page.has_prices()
