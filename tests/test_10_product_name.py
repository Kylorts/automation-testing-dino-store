from pages.products_page import ProductsPage


def test_product_name_positive(driver):
    page = ProductsPage(driver)
    page.open()
    assert page.has_product_name("Dell XPS 13")


def test_product_name_negative(driver):
    page = ProductsPage(driver)
    page.open()
    assert not page.has_product_name("Invisible Product XYZ")
