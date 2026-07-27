from config.settings import BASE_URL
from pages.base_page import BasePage


class EmpowerChicago(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.page = page
        self.register = page.get_by_text('Register Now', exact=True)

    def open_chicago_page(self):
        self.open(BASE_URL+"/events/empower-chicago-2026-the-decision-era")
        self.page.wait_for_selector("text=Register Now")

    def click_register(self):
        self.register.click()
