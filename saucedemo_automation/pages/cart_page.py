from locators.locators import CartLocators
from pages.base_page import BasePage

class CartPage(BasePage):
    def get_cart_items_count(self):
        return len(self.driver.find_elements(*CartLocators.CART_ITEMS))
