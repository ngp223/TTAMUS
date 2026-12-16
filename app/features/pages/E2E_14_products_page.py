from datetime import datetime
from selenium.common.exceptions import TimeoutException
from features.pages.base_page import BasePage
from features.config.test_config import PRODUCTS, WAIT_TIMEOUT


class ProductsPage(BasePage):
    NEW_PRODUCT_BUTTON = BasePage.by_text("Nuevo Producto")
    PRODUCT_NAME = BasePage.by_id("product-edit-name")
    PRODUCTS_SEARCH = BasePage.by_id("products-search")
    CREATE_SAVE = BasePage.by_id("product-edit-save")

    def __init__(self, driver):
        super().__init__(driver)
        self.created_product = None
        self.modified_product = None

    def access_products(self):
        self.go_to_menu(PRODUCTS)
        return self.wait_visibility(self.NEW_PRODUCT_BUTTON, timeout=WAIT_TIMEOUT)

    def create_product(self):
        self.created_product = PRODUCTS + f" QA{datetime.now():%d%m_%H%M%S}"
        self.click(self.NEW_PRODUCT_BUTTON)
        self.write_clean(self.PRODUCT_NAME, self.created_product)
        self.click_and_wait_gone(self.CREATE_SAVE, self.PRODUCT_NAME)
        self.wait_visibility(self.PRODUCTS_SEARCH, timeout=10)

    def check_product_created(self):
        self.search_and_find_row(self.PRODUCTS_SEARCH, self.by_row_text(self.created_product), self.created_product)

    def modify_product(self):
        self.search_and_find_row(self.PRODUCTS_SEARCH, self.by_row_text(self.created_product), self.created_product)
        self.click(self.EDIT)
        self.created_product += f"_modificado_{datetime.now():%H%M%S}"
        self.write_clean(self.PRODUCT_NAME, self.created_product)
        self.click_and_wait_gone(self.CREATE_SAVE, self.PRODUCT_NAME)
        self.modified_product = self.created_product
        self.wait_visibility(self.PRODUCTS_SEARCH, timeout=10)

    def check_product_modified(self):
        self.search_and_find_row(self.PRODUCTS_SEARCH, self.by_row_text(self.modified_product), self.modified_product)

    def delete_product(self):
        target = self.modified_product or self.created_product
        self.search_and_find_row(self.PRODUCTS_SEARCH, self.by_row_text(target), target)
        self.click(self.DELETE)
        self.click(self.CONFIRM_DELETE)
        self.wait_invisibility(self.CONFIRM_DELETE, timeout=10)
        self.write_clean(self.PRODUCTS_SEARCH, target)
        try:
            self.wait_invisibility(self.by_row_text(target), timeout=10)
        except TimeoutException:
            raise AssertionError(f"Sigue apareciendo tras borrar: '{target}'")