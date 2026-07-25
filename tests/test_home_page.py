from playwright.sync_api import sync_playwright
from config.settings import BASE_URL


# def test_open_homepage():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         page = browser.new_page()
#         page.goto(BASE_URL)
#         assert "Lyric" in page.title()
#         browser.close()

def test_home_page(page):
    page.goto(BASE_URL)
    assert "Lyric" in page.title()