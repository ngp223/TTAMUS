from features.pages.base_page import BasePage
from appium.webdriver.common.appiumby import AppiumBy
from features.config.test_config import WAIT_TIMEOUT, CASH_CLOSURE
from features.utils.save_load_files import save_closure
from datetime import datetime
import re, time


class CashClosurePage(BasePage):
    PARTIAL_CLOSURE = BasePage.by_id("cash-closure-partial")
    SAVE_PARTIAL = BasePage.by_id("cash-action-save")
    CANCEL_PARTIAL = BasePage.by_id("cash-action-cancel")
    PARTIAL_CASH = BasePage.by_id("cash-partial-cash")
    PARTIAL_CARD = BasePage.by_id("cash-partial-card")
    FINALIZE_CLOSURE = BasePage.by_text("Realizar Cierre")
    STAY_CONNECTED = BasePage.by_id("confirm-modal-cancel")
    CONFIRM_CLOSURE = BasePage.by_id("cash-closure-confirm")

    def open_cash_closure(self):
        self.go_to_menu(CASH_CLOSURE)
        return self.wait_visibility(self.FINALIZE_CLOSURE, timeout=WAIT_TIMEOUT)

    def get_closure_total(self):
        end_time = time.time() + 10
        while time.time() < end_time:
            elements = self.driver.find_elements(AppiumBy.XPATH, '//*[contains(@text,"€")]')
            for element in elements:
                try:
                    text = element.text.strip()
                    if re.fullmatch(r'\d{1,3}(?:\.\d{3})*,\d{2}\s*€', text):
                        print(f"Importe cierre encontrado: {text}")
                        return text
                except Exception:
                    continue
            time.sleep(0.5)
        raise Exception("No se encontró ningún importe con € en el cierre de caja")

    def complete_cash_closure(self, context):
        self.click(self.PARTIAL_CLOSURE)
        self.click(self.SAVE_PARTIAL)
        self.click(self.PARTIAL_CLOSURE)
        for locator in (self.PARTIAL_CASH, self.PARTIAL_CARD):
            element = self.wait_visibility(locator)
            raw = (element.text or element.get_attribute("content-desc") or "").strip()
            digits = re.sub(r"\D", "", raw)
            if not digits or digits.strip("0"):
                raise AssertionError(f"{locator[1]} no está a 0: '{raw}'")
        self.click(self.CANCEL_PARTIAL)
        context.last_closure_date = datetime.now().strftime("%d/%m/%Y, %H:%M")
        context.last_closure_amount = self.get_closure_total()
        print(f"Fecha cierre: {context.last_closure_date}")
        print(f"Importe cierre: {context.last_closure_amount}")
        save_closure(context.last_closure_date, context.last_closure_amount)
        self.click(self.FINALIZE_CLOSURE)
        self.click(self.STAY_CONNECTED, WAIT_TIMEOUT)
