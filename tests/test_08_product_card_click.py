from pages.products_page import ProductsPage


def test_product_card_click_positive(driver):
    page = ProductsPage(driver)
    page.open()
    page.click_first_product()
    assert "/product/" in driver.current_url


def test_product_card_click_negative(driver):
    from pages.product_detail_page import ProductDetailPage
    driver.get("https://storedemo.testdino.com/product/nonexistent-product-xyz")
    detail = ProductDetailPage(driver)
    assert not detail.has_add_to_cart_button()
