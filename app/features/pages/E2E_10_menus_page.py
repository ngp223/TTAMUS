
import random
from datetime import datetime
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import WebDriverWait
from features.pages.base_page import BasePage
from features.config.test_config import WAIT_TIMEOUT


class MenusPage(BasePage):
    MENUS = BasePage.by_text("Menús")
    NEW_MENU = BasePage.by_id("menus-add")
    MENU_NAME = BasePage.by_id("menu-edit-name")
    NEXT = BasePage.by_id("menu-edit-next")
    PRODUCT = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceIdMatches(".*section-section-{}-.*button-picker__item-.*")')
    SAVE_MENU = BasePage.by_id("menu-edit-save")
    EDIT = (AppiumBy.XPATH, './/*[contains(@resource-id,"-span-col-1-button-tam-btn-2-span-tam-btn__content-1-span-tam-btn__icon-1")]')
    TRASH = (AppiumBy.XPATH, './/*[contains(@resource-id,"menus-delete-")]')
    DELETE = BasePage.by_id("confirm-modal-accept")
    ADD_PRODUCT = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceIdMatches("cdk-dialog-.*tam-menu-edit-modal-1-tam-dialog-layout-tam-dialog-1-div-tam-dialog__body-1-div-sections-1-section-section-{section}-div-section__body-1-button-link-1.*")')
    MENU_NAME_XPATH = '//*[@text="{}"]'
    ICONS = ("add", "check", "check_circle")

    def __init__(self, driver):
        super().__init__(driver)
        self.created_menu = None
        self.modified_description = None

    def _pick_product(self, locator, selected_products):
        items = []
        for p in self.driver.find_elements(*locator):
            lines = [l for l in p.text.strip().splitlines() if l.strip() and l.strip() not in self.ICONS]
            if lines and lines[0].strip() not in selected_products:
                items.append((p, lines[0].strip()))
        if not items:
            return False
        product, name = random.choice(items)
        product.click()
        return name

    def select_product(self, section, selected_products):
        add_product = (self.ADD_PRODUCT[0], self.ADD_PRODUCT[1].format(section=section))
        self.click(add_product, timeout=45)
        locator = (self.PRODUCT[0], self.PRODUCT[1].format(section))
        name = WebDriverWait(self.driver, 15, ignored_exceptions=(StaleElementReferenceException,)).until(lambda d: self._pick_product(locator, selected_products))
        selected_products.append(name)
        print(f"Producto seleccionado en sección {section}: {name}")

    def open_menus(self):
        if self._is_visible(self.EXPAND_MENU):
            self.click(self.EXPAND_MENU, WAIT_TIMEOUT)
            self.wait_invisibility(self.EXPAND_MENU, WAIT_TIMEOUT)
        self.click(self.MANAGEMENT, WAIT_TIMEOUT)
        self.click(self.MENUS, WAIT_TIMEOUT)

    def create_menu(self):
        self.created_menu = f"Menu diario QA {datetime.now().strftime('%Y%m%d_%H%M%S')}"
        self.click(self.NEW_MENU, WAIT_TIMEOUT)
        self.write(self.MENU_NAME, self.created_menu, timeout=WAIT_TIMEOUT)
        self.click(self.NEXT)
        selected_products = []
        for section in (1, 2, 3):
            self.select_product(section, selected_products)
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
