"""Inventory (products) page for SauceDemo (public demo site)."""


class InventoryPage:
    TITLE = ".title"
    ITEM_NAMES = "[data-test='inventory-item-name']"
    ITEM_PRICES = ".inventory_item_price"
    SORT_SELECT = "[data-test='product-sort-container']"
    CART_LINK = "[data-test='shopping-cart-link']"
    CART_BADGE = ".shopping_cart_badge"

    def __init__(self, page):
        self.page = page

    def get_title(self):
        return self.page.locator(self.TITLE).inner_text().strip()

    def get_item_names(self):
        return self.page.locator(self.ITEM_NAMES).all_inner_texts()

    def get_item_prices(self):
        texts = self.page.locator(self.ITEM_PRICES).all_inner_texts()
        return [float(text.replace("$", "").strip()) for text in texts]

    def sort_by(self, value):
        """Sort by a <select> value: 'az', 'za', 'lohi' or 'hilo'."""
        self.page.select_option(self.SORT_SELECT, value)

    @staticmethod
    def _slug(item_name):
        return item_name.lower().replace(" ", "-").replace(".", "")

    def add_to_cart(self, item_name):
        """Add one item to the cart by its displayed name."""
        slug = self._slug(item_name)
        self.page.click(f"[data-test='add-to-cart-{slug}']")

    def get_cart_count(self):
        """Return the cart badge count, or 0 when the badge is hidden."""
        badge = self.page.locator(self.CART_BADGE)
        if badge.count() == 0:
            return 0
        return int(badge.inner_text().strip())

    def open_cart(self):
        self.page.click(self.CART_LINK)
