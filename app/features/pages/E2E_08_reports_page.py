from appium.webdriver.common.appiumby import AppiumBy
from features.pages.base_page import BasePage
from features.config.test_config import WAIT_TIMEOUT, REPORTS, SHIFT_EMPLOYEE, SHIFT_EMPLOYEE2


class ReportsPage(BasePage):
    PERSONAL = (AppiumBy.ACCESSIBILITY_ID, "Personal: Abrir informe")
    CONTENT = (AppiumBy.CLASS_NAME, "android.webkit.WebView")
    TEXT_FIND = "Gasto por comensal"

    def open_reports(self):
        self.go_to_menu(REPORTS)

    def open_personal_report(self):
        self.scroll_until_visible(self.by_text_contains(self.TEXT_FIND), self.CONTENT, max_scrolls=6)
        self.wait_visibility(self.by_text_contains(self.TEXT_FIND), WAIT_TIMEOUT)
        print("Informe Gasto por comensal localizado")
        self.click(self.PERSONAL, WAIT_TIMEOUT)

    def verify_personal_report(self):
        for employee in (SHIFT_EMPLOYEE, SHIFT_EMPLOYEE2):
            self.scroll_until_visible(self.by_text_contains(employee), self.CONTENT, max_scrolls=6)
            self.wait_visibility(self.by_text_contains(employee), WAIT_TIMEOUT)
            print(f"Empleado comprobado en el informe Personal: {employee}")