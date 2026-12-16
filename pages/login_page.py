"""Login page for SauceDemo (public demo site)."""


class LoginPage:
    USERNAME_INPUT = "#user-name"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MESSAGE = "[data-test='error']"

    def __init__(self, page):
        self.page = page

    def login(self, username, password):
        """Fill the login form and submit it."""
        self.page.fill(self.USERNAME_INPUT, username)
        self.page.fill(self.PASSWORD_INPUT, password)
        self.page.click(self.LOGIN_BUTTON)

    def get_error_message(self):
        """Return the visible login error text, or an empty string."""
        locator = self.page.locator(self.ERROR_MESSAGE)
        if locator.count() == 0:
            return ""
        return locator.inner_text().strip()
