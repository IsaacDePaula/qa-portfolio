"""Cart page for SauceDemo (public demo site)."""


class CartPage:
    TITLE = ".title"
    ITEM_NAMES = "[data-test='inventory-item-name']"
    CHECKOUT_BUTTON = "[data-test='checkout']"
    CONTINUE_SHOPPING_BUTTON = "[data-test='continue-shopping']"

    def __init__(self, page):
        self.page = page

    def get_title(self):
        return self.page.locator(self.TITLE).inner_text().strip()

    def get_item_names(self):
        return self.page.locator(self.ITEM_NAMES).all_inner_texts()

    @staticmethod
    def _slug(item_name):
        return item_name.lower().replace(" ", "-").replace(".", "")

    def remove_item(self, item_name):
        """Remove one item from the cart by its displayed name."""
        slug = self._slug(item_name)
        self.page.click(f"[data-test='remove-{slug}']")

    def click_checkout(self):
        self.page.click(self.CHECKOUT_BUTTON)
