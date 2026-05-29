from pages.products_page import ProductsPage


def test_product_price_positive(driver):
    page = ProductsPage(driver)
    page.open()
    assert page.has_prices()


def test_product_price_negative(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("xyzabc")
    assert not page.has_prices()
