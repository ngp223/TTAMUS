from datetime import datetime
from features.pages.base_page import BasePage
from features.config.test_config import WAIT_TIMEOUT, RESERVATIONS
import time


class ReservationsListPage(BasePage):
    RESERVATION = BasePage.by_id("reservations-new")
    VIEW_LIST = BasePage.by_id("reservations-view-list")
    NAME = BasePage.by_id("reservation-name")
    SEARCH_RESERVATION = BasePage.by_id("reservations-search")
    SAVE_RESERVATION = BasePage.by_id("reservation-save")
    RECORD_ARRIVAL = BasePage.by_text("Marcar llegada")
    EDIT = BasePage.by_text("Editar")
    CANCEL = BasePage.by_text("Cancelar")
    NO_RESERVATIONS = BasePage.by_text("No hay reservas")
    DINERS = BasePage.by_id("reservation-party-size")
    THREE_DOTS = BasePage.by_resource_id_matches(".*div-item__actions-1-button-tam-btn-[12]")

    def __init__(self, driver):
        super().__init__(driver)
        self.created_reservation = None

    def access_reservation(self):
        self.go_to_menu(RESERVATIONS)
        return self.wait_visibility(self.RESERVATION, timeout=WAIT_TIMEOUT)

    def create_reservation(self):
        self.click(self.RESERVATION, WAIT_TIMEOUT)
        self.created_reservation = f"ClienteQA_{datetime.now().strftime('%H%M%S%d%m%Y')}"
        self.write(self.NAME, self.created_reservation, timeout=WAIT_TIMEOUT)
        self.click(self.SAVE_RESERVATION, WAIT_TIMEOUT)
        self.click(self.VIEW_LIST, WAIT_TIMEOUT)

    def search_reservation(self):
        if not self.created_reservation:
            raise Exception("No existe reserva creada para comprobar")
        self.search_and_find(self.SEARCH_RESERVATION, self.created_reservation, timeout=WAIT_TIMEOUT)

    def check_reservation(self):
        self.click(self.RECORD_ARRIVAL, WAIT_TIMEOUT)

    def edit_reservation(self):
        self.click(self.THREE_DOTS, WAIT_TIMEOUT)
        self.click(self.EDIT, WAIT_TIMEOUT)
        self.write_clean(self.DINERS, "", WAIT_TIMEOUT)
        self.value_write(self.DINERS, "3", WAIT_TIMEOUT)
        self.click_and_wait_gone(self.SAVE_RESERVATION, self.DINERS, WAIT_TIMEOUT)

    def cancel_reservation(self):
        self.click(self.THREE_DOTS, WAIT_TIMEOUT)
        self.click(self.CANCEL, WAIT_TIMEOUT)

    def verify_cancel_reservation(self):
        if not self.created_reservation:
            raise Exception("No existe reserva creada para comprobar")
        self.search_and_find(self.SEARCH_RESERVATION, self.created_reservation, timeout=WAIT_TIMEOUT)
        self.wait_visibility(self.NO_RESERVATIONS, timeout=WAIT_TIMEOUT)
