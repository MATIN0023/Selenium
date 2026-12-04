from selenium.webdriver.common.by import By
from pages.base_page import BasePage


def test_example_domain_title(driver):
    """Verify basic navigation and page title on example.com."""
    page = BasePage(driver)
    page.open("https://example.com")
    assert "Example Domain" in driver.title


def test_login_success(driver):
    """Verify successful login flow on the-internet.herokuapp.com."""
    page = BasePage(driver)
    page.open("https://the-internet.herokuapp.com/login")

    page.type_text((By.ID, "username"), "tomsmith")
    page.type_text((By.ID, "password"), "SuperSecretPassword!")
    page.click((By.CSS_SELECTOR, "button[type='submit']"))

    flash = page.find_visible((By.ID, "flash"))
    assert "You logged into a secure area!" in flash.text
