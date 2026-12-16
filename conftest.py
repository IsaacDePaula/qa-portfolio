"""Shared fixtures for API and UI tests.

Page Objects contain no assertions. Assertions live in the tests.
"""

import pytest
import requests
from playwright.sync_api import sync_playwright

API_BASE_URL = "https://jsonplaceholder.typicode.com"
UI_BASE_URL = "https://www.saucedemo.com"


@pytest.fixture(scope="session")
def api_base_url():
    """Base URL of the public fake REST API used for API tests."""
    return API_BASE_URL


@pytest.fixture(scope="session")
def api_session():
    """A shared requests session for API tests."""
    session = requests.Session()
    session.headers.update({"Accept": "application/json"})
    yield session
    session.close()


@pytest.fixture(scope="session")
def browser():
    """A single headless Chromium browser for the UI test session."""
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=True,
            args=["--no-sandbox"],
        )
        yield browser
        browser.close()


@pytest.fixture()
def page(browser):
    """A fresh browser context and page for each UI test."""
    context = browser.new_context()
    page = context.new_page()
    page.goto(UI_BASE_URL)
    yield page
    context.close()
