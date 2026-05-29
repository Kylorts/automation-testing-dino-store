from pages.home_page import HomePage


def test_email_missing_domain_positive(driver):
    page = HomePage(driver)
    page.open()
    page.enter_email("user@gmail.com")
    is_valid = driver.execute_script(
        "return document.querySelector('input[type=\"email\"]').validity.valid"
    )
    assert is_valid


def test_email_missing_domain_negative(driver):
    page = HomePage(driver)
    page.open()
    page.enter_email("user@")
    is_valid = driver.execute_script(
        "return document.querySelector('input[type=\"email\"]').validity.valid"
    )
    assert not is_valid
