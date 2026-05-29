from pages.products_page import ProductsPage
from pages.product_detail_page import ProductDetailPage


def test_product_name_consistency_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_product_by_name("Rode NT1-A")

    detail = ProductDetailPage(driver)
    assert "Rode NT1-A" in detail.get_product_name()


def test_product_name_consistency_negative(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_product_by_name("Rode NT1-A")

    detail = ProductDetailPage(driver)
    assert "Dell XPS" not in detail.get_product_name()
