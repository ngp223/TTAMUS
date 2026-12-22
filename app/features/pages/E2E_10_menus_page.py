import random
import time
from datetime import datetime
from appium.webdriver.common.appiumby import AppiumBy
from features.pages.base_page import BasePage
from features.config.test_config import WAIT_TIMEOUT


class MenusPage(BasePage):
    MENUS = BasePage.by_text("Menús")
    NEW_MENU = BasePage.by_id("menus-add")
    MENU_NAME = BasePage.by_id("menu-edit-name")
    NEXT = BasePage.by_id("menu-edit-next")
    PRODUCT_ID = ".*section-section-{section}-div-section__body-1-div-picker-1-div-picker__list-1-button-picker__item-{item}"
    DIALOG_BODY = BasePage.by_resource_id_matches(".*tam-dialog-1-div-tam-dialog__body-1")
    SAVE_MENU = BasePage.by_id("menu-edit-save")
    EDIT = (AppiumBy.XPATH, './/*[contains(@resource-id,"-span-col-1-button-tam-btn-2-span-tam-btn__content-1-span-tam-btn__icon-1")]')
    TRASH = (AppiumBy.XPATH, './/*[contains(@resource-id,"menus-delete-")]')
    DELETE = BasePage.by_id("confirm-modal-accept")
    ANY_TRASH = BasePage.by_resource_id_matches("menus-delete-demo-.*")
    ADD_PRODUCT = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceIdMatches("cdk-dialog-.*tam-menu-edit-modal-1-tam-dialog-layout-tam-dialog-1-div-tam-dialog__body-1-div-sections-1-section-section-{section}-div-section__body-1-button-link-1.*")')
    MENU_NAME_XPATH = '//*[@text="{}"]'

    def __init__(self, driver):
        super().__init__(driver)
        self.created_menu = None
        self.modified_description = None

    def select_product(self, section, item):
        add_product = (self.ADD_PRODUCT[0], self.ADD_PRODUCT[1].format(section=section))
        print(f"Sección {section}: añadir producto")
        button = self.scroll_until_visible(add_product, self.DIALOG_BODY, percent=0.4)
        body = self.wait_visibility(self.DIALOG_BODY)
        # En la parte baja del diálogo el toque no llega: subimos el botón
        if button.rect["y"] > body.rect["y"] + body.rect["height"] * 0.6:
            self.driver.execute_script("mobile: scrollGesture", {"elementId": body.id, "direction": "down", "percent": 0.4})
            time.sleep(2)
        self.click(add_product, timeout=45)
        time.sleep(3)

        if self.driver.is_keyboard_shown():
            self.driver.execute_script("mobile: pressKey", {"keycode": 4})
            time.sleep(2)

        product = self.by_resource_id_matches(self.PRODUCT_ID.format(section=section, item=item))
        # El selector puede abrirse por debajo de la pantalla
        element = self.scroll_until_visible(product, self.DIALOG_BODY, percent=0.4, max_scrolls=8)
        name = element.text
        element.click()
        print(f"Producto pulsado en sección {section}: {name}")
        time.sleep(1)

    def open_menus(self):
        if self._is_visible(self.EXPAND_MENU):
            self.click(self.EXPAND_MENU, WAIT_TIMEOUT)
            self.wait_invisibility(self.EXPAND_MENU, WAIT_TIMEOUT)
        self.click(self.MANAGEMENT, WAIT_TIMEOUT)
        self.click(self.MENUS, WAIT_TIMEOUT)
        # Esperar a que cargue el listado antes de crear un menú
        self.wait_visibility(self.ANY_TRASH, timeout=20)

    def create_menu(self):
        self.created_menu = f"Menu diario QA {datetime.now().strftime('%Y%m%d_%H%M%S')}"
        self.click(self.NEW_MENU, WAIT_TIMEOUT)
        self.write(self.MENU_NAME, self.created_menu, timeout=WAIT_TIMEOUT)
        self.click(self.NEXT)
        # Tres productos distintos entre los 15 primeros, uno por sección
        for section, item in enumerate(random.sample(range(1, 16), 3), start=1):
            self.select_product(section, item)
        self.click(self.SAVE_MENU, WAIT_TIMEOUT)
        self.find_menu()

    def find_menu(self):
        if not self.created_menu:
            raise Exception("No existe menu")
        return self.wait_visibility((AppiumBy.XPATH, self.MENU_NAME_XPATH.format(self.created_menu)), WAIT_TIMEOUT)

    def find_menu_action(self, action):
        row = self.find_menu().find_element(AppiumBy.XPATH, './ancestor::*[starts-with(@resource-id,"cdk-drop-list-") and contains(@resource-id,"div-cdk-drag-")][last()]')
        return row.find_element(*action)

    def modify_menu(self):
        self.click(self.find_menu_action(self.EDIT), WAIT_TIMEOUT)
        self.modified_description = f"Menu diario QA {datetime.now().strftime('%Y%m%d_%H%M%S')} modificado"
        self.write(self.MENU_NAME, self.modified_description, timeout=WAIT_TIMEOUT)
        self.click(self.NEXT, WAIT_TIMEOUT)
        self.click(self.SAVE_MENU, WAIT_TIMEOUT)
        self.created_menu = self.modified_description

    def verify_modified_menu(self):
        self.find_menu()

    def delete_menu(self):
        self.click(self.find_menu_action(self.TRASH), WAIT_TIMEOUT)
        self.click(self.DELETE, WAIT_TIMEOUT)
        self.wait_invisibility((AppiumBy.XPATH, self.MENU_NAME_XPATH.format(self.created_menu)), WAIT_TIMEOUT)