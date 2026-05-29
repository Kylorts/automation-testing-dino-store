from pages.products_page import ProductsPage


def test_search_long_string_positive(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("Dell XPS")
    assert page.has_product_name("Dell XPS 13")


def test_search_long_string_negative(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("a" * 100)
    assert "14" not in page.get_product_count_text()
