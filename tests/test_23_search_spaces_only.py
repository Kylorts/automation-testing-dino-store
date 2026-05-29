from pages.products_page import ProductsPage


def test_search_spaces_only_positive(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("Dell")
    assert page.has_product_name("Dell")


def test_search_spaces_only_negative(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("   ")
    assert not page.has_product_name("Dell")
