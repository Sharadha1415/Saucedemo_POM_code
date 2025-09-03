from locators.locators import InventoryLocators
from pages.base_page import BasePage

class InventoryPage(BasePage):
    def add_backpack_to_cart(self):
        self.click(InventoryLocators.ADD_TO_CART_BTN)

    def go_to_cart(self):
        self.click(InventoryLocators.CART_ICON)
