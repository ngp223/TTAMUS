from features.pages.base_page import BasePage
from features.config.test_config import WAIT_TIMEOUT, INVOICE
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException

from datetime import datetime
import time
import random


class BillingPage(BasePage):
    NEW_INVOICE = BasePage.by_text("Emitir")
    TOTAL_INVOICE = BasePage.by_text("Factura completa")
    CONCEPT = BasePage.by_id("invoice-new-line-concept-draft-line-1")
    QUANTITY = BasePage.by_id("invoice-new-line-quantity-draft-line-1")
    PRICE = BasePage.by_id("invoice-new-line-price-draft-line-1")
    CUSTOMER = BasePage.by_id("invoice-new-saved-customer")
    OPTION_CUSTOMER = BasePage.by_id("invoice-new-saved-customer-opt-2")
    CONFIRM_INVOICE = BasePage.by_text("Confirmar y Emitir Factura")
    CONCEPT_VALUE = "ProductoQA"
    QUANTITY_VALUE = str(random.randint(1, 50))
    PRICE_VALUE = str(random.randint(10, 100))

    def __init__(self, driver):
        super().__init__(driver)
        self.total_invoice = None
        self.date_invoice = None
        self.date_invoice_end = None

    def open_billing(self):
        self.go_to_menu(INVOICE)
        return self.wait_visibility(self.NEW_INVOICE, timeout=WAIT_TIMEOUT)

    def create_new_invoice(self):
        self.click(self.NEW_INVOICE)
        self.click(self.TOTAL_INVOICE) 
        self.click(self.CUSTOMER)
        self.click(self.OPTION_CUSTOMER)
        self.write(self.CONCEPT, self.CONCEPT_VALUE)
        self.wait_visibility(self.QUANTITY).clear()
        time.sleep(1)
        self.value_write(self.QUANTITY, self.QUANTITY_VALUE)
        self.value_write(self.PRICE, self.PRICE_VALUE)
        self.driver.hide_keyboard()
        now = datetime.now()
        self.date_invoice = f"{now.day}/{now.month}/{now.year}, {now.hour}:{now.minute:02d}"
        self.total_invoice = int(self.QUANTITY_VALUE) * int(self.PRICE_VALUE)
        self.click(self.CONFIRM_INVOICE)
        end = datetime.now()
        self.date_invoice_end = f"{end.day}/{end.month}/{end.year}, {end.hour}:{end.minute:02d}"

    def invoice_appears_in_list(self):
        price = f"{self.total_invoice:,}".replace(",", ".") + ",00"
        self.wait_text(self.by_resource_id_matches(".*button-item-[0-9]+"), price, WAIT_TIMEOUT)
        return True