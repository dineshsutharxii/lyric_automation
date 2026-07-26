import pytest
from playwright.sync_api import sync_playwright
from config.settings import HEADLESS


@pytest.fixture(scope="session")
def playwright():
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright):
    browser = playwright.chromium.launch(headless=HEADLESS, args=["--start-maximized"])
    yield browser
    browser.close()


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": None,  # Disables the default fixed viewport size
    }


@pytest.fixture
def context(browser):
    context = browser.new_context(no_viewport=True)
    yield context
    context.close()


@pytest.fixture
def page(context):
    page = context.new_page()
    yield page
    page.close()

