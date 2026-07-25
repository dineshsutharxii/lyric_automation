import pytest
from pages.home_page import HomePage

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.ui
def test_home_page(page):
    home = HomePage(page)
    home.open_home_page()
    home.verify_home_loaded()
    home.verify_home_page_title()