
from features.pages.base_page import BasePage


class PrintersPage(BasePage):
    NEW_PRINTER = BasePage.by_text("Añadir manual")
    IP = BasePage.by_id("printer-manual-ip")
    IP_VALUE = "192.168.1.122"
    SAVE = BasePage.by_id("printer-manual-save")
    PRINTERS_SEARCH = BasePage.by_id("printers-search")
    MESSAGE_1 = "No se pudo conectar con la impresora"
    MESSAGE_2 = "No se encontraron impresoras en esa subred"

    def access_printers(self):
        self.open_menu("Impresoras")

    def create_printer(self):
        self.click(self.NEW_PRINTER)
        self.write(self.IP, self.IP_VALUE)
        self.click(self.SAVE)

    def search_printer(self):
        self.click(self.PRINTERS_SEARCH)
        print("Buscando impresoras en la subred...")
        self.check_toast_message(self.MESSAGE_1)
        self.check_toast_message(self.MESSAGE_2)