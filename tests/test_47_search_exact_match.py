from pages.products_page import ProductsPage


def test_search_exact_match_positive(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("Rode NT1-A")
    assert page.has_product_name("Rode NT1-A")


def test_search_exact_match_negative(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("A-1TN edoR")
    assert not page.has_product_name("Rode NT1-A")
