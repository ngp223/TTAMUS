from features.pages.base_page import BasePage
from features.config.test_config import WAIT_TIMEOUT, CASH_CLOSURE_BUTTON
import re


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
        self.go_to_menu(CASH_CLOSURE_BUTTON)
        return self.wait_visibility(self.FINALIZE_CLOSURE, timeout=WAIT_TIMEOUT)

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
        self.click(self.FINALIZE_CLOSURE)
        self.click(self.STAY_CONNECTED, WAIT_TIMEOUT)
