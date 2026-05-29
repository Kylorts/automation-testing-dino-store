from pages.products_page import ProductsPage


def test_search_case_insensitive_positive(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("RODE")
    assert page.has_product_name("Rode NT1-A")


def test_search_case_insensitive_negative(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("XXXXNONEXISTENT")
    assert not page.has_prices()
