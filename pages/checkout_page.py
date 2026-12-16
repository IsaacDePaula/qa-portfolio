"""Checkout pages for SauceDemo (public demo site)."""


class CheckoutPage:
    FIRST_NAME_INPUT = "#first-name"
    LAST_NAME_INPUT = "#last-name"
    POSTAL_CODE_INPUT = "#postal-code"
    CONTINUE_BUTTON = "#continue"
    FINISH_BUTTON = "#finish"
    ERROR_MESSAGE = "[data-test='error']"
    COMPLETE_HEADER = ".complete-header"

    def __init__(self, page):
        self.page = page

    def fill_information(self, first_name, last_name, postal_code):
        self.page.fill(self.FIRST_NAME_INPUT, first_name)
        self.page.fill(self.LAST_NAME_INPUT, last_name)
        self.page.fill(self.POSTAL_CODE_INPUT, postal_code)

    def click_continue(self):
        self.page.click(self.CONTINUE_BUTTON)

    def click_finish(self):
        self.page.click(self.FINISH_BUTTON)

    def get_error_message(self):
        locator = self.page.locator(self.ERROR_MESSAGE)
        if locator.count() == 0:
            return ""
        return locator.inner_text().strip()

    def get_complete_header(self):
        locator = self.page.locator(self.COMPLETE_HEADER)
        if locator.count() == 0:
            return ""
        return locator.inner_text().strip()
