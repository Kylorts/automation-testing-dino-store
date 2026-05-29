from pages.products_page import ProductsPage


def test_search_keyword_number_positive(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("NT1")
    assert page.has_product_name("Rode NT1-A")


def test_search_keyword_number_negative(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("99999")
    assert not page.has_prices()
