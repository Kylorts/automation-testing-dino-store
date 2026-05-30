from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from pages.products_page import ProductsPage

# Total scenario: 5

# Scenario 01: Search product
def test_01_search_product_positive(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("Rode")
    assert page.has_product_name("Rode NT1-A")

def test_01_search_product_negative(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("zzz_nonexistent_product_zzz")
    assert not page.has_prices()


# Scenario 02: Search exact match
def test_02_search_exact_match_positive(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("Rode NT1-A")
    assert page.has_product_name("Rode NT1-A")

def test_02_search_exact_match_negative(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("A-1TN edoR")
    assert not page.has_product_name("Rode NT1-A")


# Scenario 03: Search keyword number/alphanumeric
def test_03_search_keyword_number_positive(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("NT1")
    assert page.has_product_name("Rode NT1-A")

def test_03_search_keyword_number_negative(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("99999")
    assert not page.has_prices()


# Scenario 04: Search case-insensitive
def test_04_search_case_insensitive_positive(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("RODE")
    assert page.has_product_name("Rode NT1-A")

def test_04_search_case_insensitive_negative(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("XXXXNONEXISTENT")
    assert not page.has_prices()


# Scenario 05: Clear keyword search
def test_05_search_clear_keyword_positive(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("Rode NT1-A")
    page.clear_search()
    WebDriverWait(driver, 5).until(
        lambda d: len(d.find_elements(By.XPATH, "//a[contains(@href,'/product/')]")) > 1
    )
    assert page.get_visible_product_count() > 1

def test_05_search_clear_keyword_negative(driver):
    page = ProductsPage(driver)
    page.open()
    page.search("zzz_nonexistent_zzz")
    assert page.get_visible_product_count() == 0
