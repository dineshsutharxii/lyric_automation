from config.settings import BASE_URL
from pages.base_page import BasePage


class BookDemo(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.page = page

        self.form = (page.frame_locator("#main iframe").frame_locator('[data-test-id="embedded-form-79c13e7f-46fc-4cab-a306-b6194b453919"]'))

    def open_a_demo(self):
        self.open(BASE_URL + "/book-a-demo")
        self.form.get_by_role("textbox",name="First Name*").wait_for()

    def fill_details(self):
        self.form.get_by_role("textbox",name="First Name*").fill("John")
        self.form.get_by_role("textbox",name="Last Name*").fill("Doe")
        self.form.get_by_role("textbox",name="Work Email*").fill("john.doe@gmaili.com")

    def submit_form(self):
        self.form.get_by_role("button",name="See Lyric in Action").click()
        self.form.get_by_text("Form submitted", exact=True).wait_for(state="visible")