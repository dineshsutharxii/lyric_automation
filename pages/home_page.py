from pages.base_page import BasePage
from config.settings import BASE_URL
from playwright.sync_api import Page

class HomePage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)
        self.video = page.locator("video").first

    def open_home_page(self):
        self.open(BASE_URL)

    def verify_home_loaded(self):
        assert self.video.is_visible()

    def verify_home_page_title(self):
        assert "Lyric" in self.get_title()