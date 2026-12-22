from datetime import datetime
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException, TimeoutException
from appium.webdriver.common.appiumby import AppiumBy


class BasePage:
    EDIT = (AppiumBy.ACCESSIBILITY_ID, "Editar")
    DELETE = (AppiumBy.ACCESSIBILITY_ID, "Eliminar")
    CONFIRM_DELETE = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("confirm-modal-accept")')
    EXPAND_MENU = (AppiumBy.ACCESSIBILITY_ID, "Expandir menú")
    MANAGEMENT = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Gestión")')
    MENU_WITHOUT_MANAGEMENT = ("Vista de mesas", "Reservas", "Cerrar caja", "Cerrar Caja", "Mapa de mesas", "Usuarios", "Peticiones")

    def __init__(self, driver):
        self.driver = driver

    @staticmethod
    def by_id(resource_id):
        return AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().resourceId("{resource_id}")'

    @staticmethod
    def by_text(text):
        return AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{text}")'

    @staticmethod
    def by_text_contains(text):
        return AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().textContains("{text}")'

    @staticmethod
    def by_text_matches(regex):
        return AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().textMatches("{regex}")'

    @staticmethod
    def by_row_text(text):
        return AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{text}").className("android.widget.TextView")'

    @staticmethod
    def by_menu(label):
        return AppiumBy.XPATH, f'//android.widget.Button[starts-with(@text,"{label}") or starts-with(@content-desc,"{label}")]'

    @staticmethod
    def by_resource_id_matches(value):
        return AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().resourceIdMatches("{value}")'

    def _is_visible(self, locator):
        try:
            return any(e.is_displayed() for e in self.driver.find_elements(*locator))
        except StaleElementReferenceException:
            return False

    def go_to_menu(self, label, timeout=15):
        target = self.by_menu(label)
        if self._is_visible(self.EXPAND_MENU):
            self.click(self.EXPAND_MENU, timeout)
            WebDriverWait(self.driver, timeout).until(lambda d: not self._is_visible(self.EXPAND_MENU), message="El menú no se expandió")
        if label not in self.MENU_WITHOUT_MANAGEMENT and not self._is_visible(target):
            self.click(self.MANAGEMENT, timeout)
        self.click(target, timeout)

    def open_section(self, label, own_locator, timeout=15):
        # Si ya está en su página no hace nada; si no, la busca en el menú
        if not self._is_visible(own_locator):
            self.go_to_menu(label, timeout)

    def wait_clickable(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))

    def click(self, locator, timeout=15):
        element = self.wait_clickable(locator, timeout)
        element.click()
        return element

    def open_menu(self, text):
        self.scroll_text_any(text)
        return self.click(self.by_text(text))

    def click_and_wait_gone(self, click_locator, gone_locator, timeout=20):
        self.click(click_locator, timeout)
        self.wait_invisibility(gone_locator, timeout)

    def confirm_delete(self, delete_locator, gone_locator, timeout=15):
        self.click(delete_locator, timeout)
        self.click(self.CONFIRM_DELETE, timeout)
        self.wait_invisibility(gone_locator, timeout)

    def write(self, locator, text, timeout=15):
        element = self.wait_visibility(locator, timeout)
        element.clear()
        element.send_keys(text)
        return element

    def search_and_find(self, search_locator, text, timeout=15, attempts=3):
        for attempt in range(attempts):
            self.write_clean(search_locator, text, timeout)
            try:
                return self.wait_visibility(self.by_text(text), timeout=5)
            except TimeoutException:
                if attempt == attempts - 1:
                    raise

    def value_write(self, locator, text, timeout=15):
        element = self.wait_visibility(locator, timeout)
        element.click()
        self.driver.execute_script("mobile: type", {"text": str(text)})
        return element

    def exists(self, locator, timeout=3):
        try:
            WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))
            return True
        except Exception:
            return False

    def wait_visibility(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    def wait_invisibility(self, locator, timeout=15):
        WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))

    def wait_text(self, locator, text, timeout=15):
        return WebDriverWait(self.driver, timeout).until(lambda d: text in d.find_element(*locator).text)

    def scroll_text(self, text):
        return self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, f'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().text("{text}"))')

    def scroll_id(self, resource_id):
        return self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, f'new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().resourceId("{resource_id}"))')

    def scroll_until_visible(self, locator, container, direction="down", percent=0.6, max_scrolls=20):
        for _ in range(max_scrolls):
            found = self.driver.find_elements(*locator)
            if found and found[0].is_displayed():
                return found[0]
            self.driver.execute_script("mobile: scrollGesture", {"elementId": self.wait_visibility(container).id, "direction": direction, "percent": percent})
        raise TimeoutException(f"No se ha podido llegar a {locator}")

    def scroll_text_any(self, text, max_swipes=15):
        try:
            if self.driver.is_keyboard_shown():
                self.driver.hide_keyboard()
        except Exception:
            pass
        count = len(self.driver.find_elements(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().scrollable(true)'))
        for i in range(max(count, 1)):
            ui = f'new UiScrollable(new UiSelector().scrollable(true).instance({i})).setMaxSearchSwipes({max_swipes}).scrollIntoView(new UiSelector().text("{text}"))'
            try:
                return self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, ui)
            except NoSuchElementException:
                continue
        raise NoSuchElementException(f'No se encontró "{text}" en ninguno de los {count} scrollables')

    def _wait_row_match(self, date_locator, amount_locator, date_matches, expected_date, expected_amount, timeout):
        found = {}

        def matches(driver):
            found["date"] = driver.find_element(*date_locator).text.strip()
            found["amount"] = driver.find_element(*amount_locator).text.strip()
            return date_matches(found["date"]) and found["amount"] == expected_amount.strip()

        try:
            WebDriverWait(self.driver, timeout,
                          ignored_exceptions=(NoSuchElementException, StaleElementReferenceException)).until(matches)
            print(f"Encontrado en el historial: fecha={found['date']!r}, importe={found['amount']!r}")
            return True
        except TimeoutException:
            print(f"Fecha encontrada: {found.get('date')!r} | esperada: {expected_date!r}")
            print(f"Importe encontrado: {found.get('amount')!r} | esperado: {expected_amount!r}")
            return False

    def wait_date_amount_match(self, date_locator, amount_locator, expected_date, expected_amount, timeout=15, tolerance=60):
        # Cierres: en pantalla la hora va después de "·"
        expected_time = datetime.strptime(expected_date.strip(), "%d/%m/%Y, %H:%M").strftime("%H:%M")
        return self._wait_row_match(date_locator, amount_locator,
                                    lambda text: text.split("·")[-1].strip() == expected_time,
                                    expected_time, expected_amount, timeout)

    def wait_ticket_match(self, date_locator, amount_locator, expected_date, expected_amount, timeout=15):
        # Tickets: en pantalla aparece "dd/mm/aaaa, HH:MM"
        return self._wait_row_match(date_locator, amount_locator,
                                    lambda text: text == expected_date.strip(),
                                    expected_date, expected_amount, timeout)

    def check_toast_message(self, message, timeout=15):
        try:
            WebDriverWait(self.driver, timeout, poll_frequency=0.1).until(EC.visibility_of_element_located(self.by_text_contains(message)))
        except TimeoutException:
            print(f"NO: {message}")
            raise TimeoutException(f"No se encontró el mensaje: {message}") from None
        print(f"SI: {message}")
        return True

    def write_clean(self, locator, text, timeout=15):
        element = self.wait_visibility(locator, timeout)
        element.click()
        element.clear()
        if text:
            element.send_keys(text)
        return element

    def search_and_find_row(self, search_locator, row_locator, text, timeout=5, attempts=3):
        for attempt in range(attempts):
            self.write_clean(search_locator, text)
            if self.exists(row_locator, timeout):
                return True
        raise AssertionError(f"No aparece en listado: '{text}'")