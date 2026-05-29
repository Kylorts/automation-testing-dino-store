from pages.products_page import ProductsPage


def test_product_rating_positive(driver):
    page = ProductsPage(driver)
    page.open()
    assert page.has_ratings()


def test_product_rating_negative(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("xyzabc")
    assert not page.has_ratings()
