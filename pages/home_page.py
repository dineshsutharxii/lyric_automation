from pages.base_page import BasePage
from config.settings import BASE_URL
from playwright.sync_api import Page, expect


class HomePage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)
        self.video = page.locator("video").first
        self.page = page

    def open_home_page(self):
        self.open(BASE_URL)

    def verify_home_loaded(self):
        assert self.video.is_visible()

    def verify_home_page_title(self):
        assert "Lyric" in self.get_title()

    def login(self, email, password):
        self.page.get_by_role('textbox', name='Your email address').fill(email)
        self.page.get_by_role('textbox', name='The password you picked').fill(password)
        self.page.get_by_role('button', name='Sign in').click()

    def go_to_oppo(self):
        self.open('https://app.gohighlevel.com/v2/location/AdlCbHOjQCb7jN3CAg0X/opportunities')

    def verify_oppo_is_present(self, name):
        expect(self.page.get_by_role("link", name="Test Ds 1")).to_be_visible()
