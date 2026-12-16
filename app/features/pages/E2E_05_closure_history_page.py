from features.pages.base_page import BasePage
from features.utils.save_load_files import load_closure
from features.config.test_config import WAIT_TIMEOUT, CLOSING_HISTORY


class ClosureHistoryPage(BasePage):
    ROW = "tamus-pos-tam-layout-1-tam-shell-tam-shell-1-div-tam-shell__main-1-main-tam-shell__content-1-div-view-area-1-div-content-1-tam-historial-cierres-page-1-tam-card-tam-card-1-div-tbody-1-div-row-1-span-col-"
    CLOSING_HISTORY = BasePage.by_text("Historial de Cierres")
    DATE_FIRST_CLOSURE = BasePage.by_id(ROW + "2-span-cell__main-1")
    AMOUNT_FIRST_CLOSURE = BasePage.by_id(ROW + "4-span-cell__main-1")

    def open_closure_history(self):
        self.go_to_menu(CLOSING_HISTORY)
        return self.wait_visibility(self.DATE_FIRST_CLOSURE, timeout=WAIT_TIMEOUT)

    def verify_closure_history(self):
        saved_closure = load_closure()
        if not saved_closure:
            raise AssertionError("No existe ningún cierre guardado para comprobar el historial")
        print(f"Cierre guardado: {saved_closure!r}")
        if not self.find_closure(saved_closure["date"], saved_closure["amount"]):
            raise AssertionError("No se encontró el cierre esperado en el historial")

    def find_closure(self, expected_date, expected_amount):
        return self.wait_date_amount_match(self.DATE_FIRST_CLOSURE, self.AMOUNT_FIRST_CLOSURE, expected_date, expected_amount, timeout=WAIT_TIMEOUT)
