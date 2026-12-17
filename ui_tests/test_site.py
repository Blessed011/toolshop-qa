import re

from playwright.sync_api import Page, expect

EMAIL = "customer@practicesoftwaretesting.com"
PASSWORD = "welcome01"


def test_home_page_shows_products(page: Page):
    page.goto("/")
    expect(page).to_have_title(re.compile("Practice Software Testing"))
    expect(page.get_by_test_id("product-name").first).to_be_visible()


def test_login_with_valid_credentials(page: Page):
    page.goto("/auth/login")
    page.get_by_test_id("email").fill(EMAIL)
    page.get_by_test_id("password").fill(PASSWORD)
    page.get_by_test_id("login-submit").click()
    expect(page).to_have_url(re.compile("/account"))


def test_login_with_wrong_password_shows_error(page: Page):
    page.goto("/auth/login")
    page.get_by_test_id("email").fill(EMAIL)
    page.get_by_test_id("password").fill("WrongPass!123")
    page.get_by_test_id("login-submit").click()
    expect(page.get_by_test_id("login-error")).to_be_visible()


def test_search_finds_product(page: Page):
    page.goto("/")
    page.get_by_test_id("search-query").fill("Pliers")
    page.get_by_test_id("search-submit").click()
    expect(page.get_by_test_id("product-name").first).to_contain_text("Pliers")


def test_add_product_to_cart(page: Page):
    page.goto("/")
    page.get_by_test_id("product-name").first.click()
    page.get_by_test_id("add-to-cart").click()
    expect(page.get_by_test_id("cart-quantity")).to_have_text("1")


def test_sort_by_price_desc(page: Page):
    page.goto("/")
    page.get_by_test_id("sort").select_option("price,desc")
    prices = page.get_by_test_id("product-price").all_inner_texts()
    numeric_prices = [
        float(text.replace("$", "").replace(",", "")) for text in prices
    ]
    assert numeric_prices == sorted(numeric_prices, reverse=True)


def test_sort_by_price_asc(page: Page):
    page.goto("/")
    page.get_by_test_id("sort").select_option("price,asc")
    prices = page.get_by_test_id("product-price").all_inner_texts()
    numeric_prices = [
        float(text.replace("$", "").replace(",", "")) for text in prices
    ]
    assert numeric_prices == sorted(numeric_prices, reverse=False)


def test_language_changed_to_deutsch(page: Page):
    page.goto("/")
    page.get_by_test_id("language-select").click()
    page.get_by_test_id("lang-de").click()
    expect(page.locator("html")).to_have_attribute("lang", "de")