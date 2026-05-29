from pages.home_page import HomePage


def test_navbar_display_positive(driver):
    page = HomePage(driver)
    page.open()
    for item in ["Home", "About Us", "Contact Us", "All Products"]:
        assert page.is_text_present(item)


def test_navbar_display_negative(driver):
    page = HomePage(driver)
    page.open()
    assert not page.is_text_present("Login")
