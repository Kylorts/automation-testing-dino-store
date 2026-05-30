from pages.products_page import ProductsPage
from pages.product_detail_page import ProductDetailPage
from pages.cart_page import CartPage

# Total Scenario : 13

# Scenario 01: Add to cart
def test_01_add_to_cart_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()
    ProductDetailPage(driver).click_add_to_cart()
    cart = CartPage(driver)
    cart.open()
    assert not cart.has_empty_message()

def test_01_add_to_cart_negative(driver):
    cart = CartPage(driver)
    cart.open()
    assert cart.has_empty_message()


# Scenario 02: Cart item name
def test_02_cart_item_name_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_product_by_name("Rode NT1-A")
    ProductDetailPage(driver).click_add_to_cart()
    cart = CartPage(driver)
    cart.open()
    assert cart.has_item("Rode NT1-A")

def test_02_cart_item_name_negative(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_product_by_name("Rode NT1-A")
    ProductDetailPage(driver).click_add_to_cart()
    cart = CartPage(driver)
    cart.open()
    assert not cart.has_item("Dell XPS 13")


# Scenario 03: Cart item price
def test_03_cart_item_price_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()
    ProductDetailPage(driver).click_add_to_cart()
    cart = CartPage(driver)
    cart.open()
    assert cart.get_item_price().startswith("$")

def test_03_cart_item_price_negative(driver):
    cart = CartPage(driver)
    cart.open()
    assert cart.has_empty_message()


# Scenario 04: Cart quantity increase
def test_04_cart_quantity_increase_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()
    ProductDetailPage(driver).click_add_to_cart()
    cart = CartPage(driver)
    cart.open()
    cart.click_increase_qty()
    assert cart.get_quantity() == "2"

def test_04_cart_quantity_increase_negative(driver):
    cart = CartPage(driver)
    cart.open()
    assert not cart.has_checkout_button()


# Scenario 05: Cart quantity decrease
def test_05_cart_quantity_decrease_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()
    ProductDetailPage(driver).click_add_to_cart()
    cart = CartPage(driver)
    cart.open()
    cart.click_increase_qty()
    cart.click_decrease_qty()
    assert cart.get_quantity() == "1"

def test_05_cart_quantity_decrease_negative(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()
    ProductDetailPage(driver).click_add_to_cart()
    cart = CartPage(driver)
    cart.open()
    assert cart.is_decrease_disabled()


# Scenario 06: Cart subtotal
def test_06_cart_subtotal_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_product_by_name("Rode NT1-A")
    ProductDetailPage(driver).click_add_to_cart()
    cart = CartPage(driver)
    cart.open()
    assert "$240" in cart.get_total()

def test_06_cart_subtotal_negative(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_product_by_name("Rode NT1-A")
    ProductDetailPage(driver).click_add_to_cart()
    cart = CartPage(driver)
    cart.open()
    cart.click_increase_qty()
    assert "$480" in cart.get_total()


# Scenario 07: Cart badge navbar
def test_07_cart_badge_navbar_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()
    ProductDetailPage(driver).click_add_to_cart()
    assert CartPage(driver).get_cart_badge() == "1"

def test_07_cart_badge_navbar_negative(driver):
    cart = CartPage(driver)
    cart.open()
    assert cart.get_cart_badge() == ""


# Scenario 08: Checkout button
def test_08_checkout_button_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()
    ProductDetailPage(driver).click_add_to_cart()
    cart = CartPage(driver)
    cart.open()
    assert cart.has_checkout_button()

def test_08_checkout_button_negative(driver):
    cart = CartPage(driver)
    cart.open()
    assert not cart.has_checkout_button()


# Scenario 09: Qty accumulated (not duplicate row)
def test_09_cart_qty_accumulated_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()
    ProductDetailPage(driver).click_add_to_cart()
    cart = CartPage(driver)
    cart.open()
    cart.click_increase_qty()
    assert cart.get_quantity() == "2"

def test_09_cart_qty_accumulated_negative(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()
    ProductDetailPage(driver).click_add_to_cart()
    cart = CartPage(driver)
    cart.open()
    assert cart.get_quantity() == "1"


# Scenario 10: Cart persist after refresh
def test_10_cart_persist_after_refresh_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()
    ProductDetailPage(driver).click_add_to_cart()
    cart = CartPage(driver)
    cart.open()
    driver.refresh()
    assert not cart.has_empty_message()

def test_10_cart_persist_after_refresh_negative(driver):
    cart = CartPage(driver)
    cart.open()
    driver.refresh()
    assert cart.has_empty_message()


# Scenario 11: Cart reset after localStorage clear
def test_11_cart_localstorage_clear_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()
    ProductDetailPage(driver).click_add_to_cart()
    cart = CartPage(driver)
    cart.open()
    assert not cart.has_empty_message()

def test_11_cart_localstorage_clear_negative(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()
    ProductDetailPage(driver).click_add_to_cart()
    driver.execute_script("localStorage.clear()")
    cart = CartPage(driver)
    cart.open()
    assert cart.has_empty_message()


# Scenario 12: Remove single item
def test_12_cart_remove_item_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_first_product()
    ProductDetailPage(driver).click_add_to_cart()
    cart = CartPage(driver)
    cart.open()
    cart.click_remove_item()
    assert cart.has_empty_message()

def test_12_cart_remove_item_negative(driver):
    cart = CartPage(driver)
    cart.open()
    assert not cart.has_remove_button()


# Scenario 13: Delete multiple different items one by one
def test_13_cart_delete_multiple_items_positive(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_product_by_index(1)
    ProductDetailPage(driver).click_add_to_cart()
    products.open()
    products.click_product_by_index(2)
    ProductDetailPage(driver).click_add_to_cart()
    cart = CartPage(driver)
    cart.open()
    cart.click_remove_item()
    assert not cart.has_empty_message()

def test_13_cart_delete_multiple_items_negative(driver):
    products = ProductsPage(driver)
    products.open()
    products.click_product_by_index(1)
    ProductDetailPage(driver).click_add_to_cart()
    products.open()
    products.click_product_by_index(2)
    ProductDetailPage(driver).click_add_to_cart()
    cart = CartPage(driver)
    cart.open()
    cart.click_remove_item()
    cart.click_remove_item()
    assert cart.has_empty_message()
