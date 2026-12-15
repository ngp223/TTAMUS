from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from features.config.test_config import TEST_EMAIL, TEST_PASSWORD, REST1, REST1_PIN, REST1_USER, REST1_USER_PIN
from features.pages.base_page import BasePage


class LoginPage(BasePage):
    EMAIL = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.EditText").instance(0)')
    PASSWORD = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.EditText").instance(1)')
    ACTIVE_TERMINAL = (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().resourceId("auth-activate")')
    REST1 = (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{REST1}")')
    OPEN_REST1 = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Entrar a este restaurante")')
    REST1_USER = (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{REST1_USER}")')
    OPEN_POS = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Entrar al POS")')
    EXPAND = (AppiumBy.ACCESSIBILITY_ID, "Expandir menú")
    POS_SHELL = (AppiumBy.ID, "tamus-pos-tam-layout-1")

    def _enter_pin(self, pin):
        for digit in pin:
            self.click((AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{digit}")'))

    def login_in(self):
        in_pos = EC.any_of(EC.visibility_of_element_located(self.EXPAND),EC.visibility_of_element_located(self.POS_SHELL))
        try:
            WebDriverWait(self.driver, 8).until(in_pos)
        except TimeoutException:
            self.wait_visibility(self.EMAIL)
            self.write(self.EMAIL, TEST_EMAIL)
            self.write(self.PASSWORD, TEST_PASSWORD)
            self.driver.hide_keyboard()
            self.click(self.ACTIVE_TERMINAL, 10)
            self.click(self.REST1)
            self._enter_pin(REST1_PIN)
            self.scroll_text("Entrar a este restaurante")
            self.click(self.OPEN_REST1)
            self.click(self.REST1_USER)
            self._enter_pin(REST1_USER_PIN)
            self.click(self.OPEN_POS)
            WebDriverWait(self.driver, 25).until(in_pos)
        print("Login completado")