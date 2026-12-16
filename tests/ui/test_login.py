"""Login tests for SauceDemo (public demo site)."""

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.ui
@pytest.mark.smoke
def test_valid_login_opens_inventory(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.login("standard_user", "secret_sauce")

    assert inventory_page.get_title() == "Products"
    assert inventory_page.get_item_names()


@pytest.mark.ui
def test_locked_out_user_sees_locked_out_error(page):
    login_page = LoginPage(page)

    login_page.login("locked_out_user", "secret_sauce")

    assert "locked out" in login_page.get_error_message().lower()


@pytest.mark.ui
def test_wrong_password_shows_mismatch_error(page):
    login_page = LoginPage(page)

    login_page.login("standard_user", "wrong_password")

    error = login_page.get_error_message().lower()
    assert "do not match" in error


@pytest.mark.ui
@pytest.mark.parametrize(
    "username, password, expected_fragment",
    [
        ("", "secret_sauce", "username is required"),
        ("standard_user", "", "password is required"),
        ("", "", "username is required"),
    ],
)
def test_empty_credentials_show_required_error(page, username, password, expected_fragment):
    login_page = LoginPage(page)

    login_page.login(username, password)

    assert expected_fragment in login_page.get_error_message().lower()
