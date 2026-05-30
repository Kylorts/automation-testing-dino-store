from pages.home_page import HomePage
from pages.base_page import BasePage
from pages.products_page import ProductsPage

# Total scenario: 7

# Scenario 01: Load homepage
def test_01_load_homepage_positive(driver):
    page = HomePage(driver)
    page.open()
    assert page.get_title() == "TestDino Demo Store - Premium Electronics & Gadgets Online"

def test_01_load_homepage_negative(driver):
    driver.get("https://storedemo.testdino.com/nonexistent-page")
    assert driver.title != "TestDino | Demo Store"


# Scenario 02: Navigate All Products
def test_02_navigate_all_products_positive(driver):
    page = HomePage(driver)
    page.open()
    page.click_nav_link("All Products")
    assert driver.current_url == "https://storedemo.testdino.com/products"

def test_02_navigate_all_products_negative(driver):
    driver.get("https://storedemo.testdino.com/products-wrong")
    assert BasePage(driver).is_text_present("Page not found")


# Scenario 03: Navigate About Us
def test_03_navigate_about_us_positive(driver):
    page = HomePage(driver)
    page.open()
    page.click_nav_link("About Us")
    assert driver.current_url == "https://storedemo.testdino.com/about-us"

def test_03_navigate_about_us_negative(driver):
    driver.get("https://storedemo.testdino.com/about")
    assert BasePage(driver).is_text_present("Page not found")


# Scenario 04: Navigate Contact Us
def test_04_navigate_contact_us_positive(driver):
    page = HomePage(driver)
    page.open()
    page.click_nav_link("Contact Us")
    assert driver.current_url == "https://storedemo.testdino.com/contact-us"

def test_04_navigate_contact_us_negative(driver):
    driver.get("https://storedemo.testdino.com/contact")
    assert BasePage(driver).is_text_present("Page not found")


# Scenario 05: Navigate Cart drawer
def test_05_navigate_cart_positive(driver):
    page = HomePage(driver)
    page.open()
    page.click_cart_icon()
    assert page.is_cart_drawer_open()

def test_05_navigate_cart_negative(driver):
    driver.get("https://storedemo.testdino.com/shopping-cart")
    assert BasePage(driver).is_text_present("Page not found")


# Scenario 06: Shop Now button
def test_06_shop_now_button_positive(driver):
    page = HomePage(driver)
    page.open()
    page.click_shop_now()
    assert driver.current_url == "https://storedemo.testdino.com/products"

def test_06_shop_now_button_negative(driver):
    page = HomePage(driver)
    driver.get("https://storedemo.testdino.com/products")
    assert not page.has_shop_now_button()


# Scenario 07: Category click
def test_07_category_click_positive(driver):
    page = HomePage(driver)
    page.open()
    page.click_first_category()
    assert driver.current_url == "https://storedemo.testdino.com/products"

def test_07_category_click_negative(driver):
    driver.get("https://storedemo.testdino.com/category/nonexistent")
    assert not ProductsPage(driver).has_prices()
