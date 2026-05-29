from pages.products_page import ProductsPage


def test_product_count_positive(driver):
    page = ProductsPage(driver)
    page.open()
    assert "14" in page.get_product_count_text()


def test_product_count_negative(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("xyzabc")
    assert "14" not in page.get_product_count_text()
