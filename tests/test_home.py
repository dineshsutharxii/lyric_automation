import pytest
from pages.home_page import HomePage
from tests.book_demo import BookDemo
from tests.empower_chicago_page import EmpowerChicago
from utils.logger import log


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.ui
def test_home_page(page):
    home = HomePage(page)
    home.open_home_page()
    home.verify_home_loaded()
    home.verify_home_page_title()


def test_logger():
    log.info("Framework started")
    log.debug("Debug message")
    log.warning("Warning message")
    log.error("Error message")

