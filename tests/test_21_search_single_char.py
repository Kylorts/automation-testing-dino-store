from pages.products_page import ProductsPage


def test_search_single_char_positive(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("J")
    assert page.has_product_name("JBL")


def test_search_single_char_negative(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("Z")
    assert not page.has_product_name("Dell")
