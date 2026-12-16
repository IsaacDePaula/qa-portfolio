"""Cart, sorting and checkout tests for SauceDemo (public demo site)."""

import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def login_as_standard_user(page):
    LoginPage(page).login("standard_user", "secret_sauce")


@pytest.mark.ui
@pytest.mark.smoke
def test_add_to_cart_updates_cart_and_cart_contains_item(page):
    login_as_standard_user(page)
    inventory_page = InventoryPage(page)

    inventory_page.add_to_cart("Sauce Labs Backpack")

    assert inventory_page.get_cart_count() == 1
    inventory_page.open_cart()
    assert "Sauce Labs Backpack" in CartPage(page).get_item_names()


@pytest.mark.ui
def test_remove_from_cart_empties_cart(page):
    login_as_standard_user(page)
    inventory_page = InventoryPage(page)
    inventory_page.add_to_cart("Sauce Labs Backpack")
    inventory_page.open_cart()
    cart_page = CartPage(page)

    cart_page.remove_item("Sauce Labs Backpack")

    assert cart_page.get_item_names() == []


@pytest.mark.ui
@pytest.mark.parametrize(
    "sort_value, expected",
    [
        ("lohi", sorted),
        ("hilo", lambda prices: sorted(prices, reverse=True)),
    ],
)
def test_sort_by_price_orders_items(page, sort_value, expected):
    login_as_standard_user(page)
    inventory_page = InventoryPage(page)

    inventory_page.sort_by(sort_value)
    prices = inventory_page.get_item_prices()

    assert prices == expected(prices)


@pytest.mark.ui
def test_sort_by_name_z_to_a_orders_items(page):
    login_as_standard_user(page)
    inventory_page = InventoryPage(page)

    inventory_page.sort_by("za")
    names = inventory_page.get_item_names()

    assert names == sorted(names, reverse=True)


@pytest.mark.ui
@pytest.mark.smoke
def test_complete_checkout_end_to_end(page):
    login_as_standard_user(page)
    inventory_page = InventoryPage(page)
    inventory_page.add_to_cart("Sauce Labs Backpack")
    inventory_page.add_to_cart("Sauce Labs Bike Light")
    inventory_page.open_cart()

    cart_page = CartPage(page)
    assert cart_page.get_title() == "Your Cart"
    cart_page.click_checkout()

    checkout_page = CheckoutPage(page)
    checkout_page.fill_information("Isaac", "de Paula", "01000-000")
    checkout_page.click_continue()
    checkout_page.click_finish()

    assert "thank you for your order" in checkout_page.get_complete_header().lower()


@pytest.mark.ui
def test_checkout_with_missing_first_name_shows_error(page):
    login_as_standard_user(page)
    inventory_page = InventoryPage(page)
    inventory_page.add_to_cart("Sauce Labs Backpack")
    inventory_page.open_cart()
    CartPage(page).click_checkout()

    checkout_page = CheckoutPage(page)
    checkout_page.fill_information("", "de Paula", "01000-000")
    checkout_page.click_continue()

    assert "first name is required" in checkout_page.get_error_message().lower()
