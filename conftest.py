
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    context = browser.new_context()
    page = context.new_page()

    yield page

    context.close()

@pytest.fixture
def api_request():
    with sync_playwright() as p:
        request = p.request.new_context(
            base_url="https://jsonplaceholder.typicode.com"
        )

        yield request

        request.dispose()
