from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from pages.products_page import ProductsPage


def test_search_clear_keyword_positive(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("Rode NT1-A")
    page.clear_search()
    WebDriverWait(driver, 5).until(
        lambda d: len(d.find_elements(By.XPATH, "//a[contains(@href,'/product/')]")) > 1
    )
    assert page.get_visible_product_count() > 1


def test_search_clear_keyword_negative(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("zzz_nonexistent_zzz")
    assert page.get_visible_product_count() == 0
