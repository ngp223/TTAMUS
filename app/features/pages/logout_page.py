from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from features.pages.base_page import BasePage
from features.config.test_config import INITIAL_USER


class LogoutPage(BasePage):
    USER_NATIVE = (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{INITIAL_USER}")')
    EXIT_POS_MODE = BasePage.by_text("Salir")
    ACTIVE_TERMINAL = BasePage.by_text_contains("Activar terminal")

    def find_user(self):
        for element in self.driver.find_elements(*self.USER_NATIVE):
            if element.is_displayed() and element.is_enabled():
                return element
        return None

    def logout(self):
        WebDriverWait(self.driver, 10).until(lambda driver: self.find_user()).click()
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.EXIT_POS_MODE)).click()
        WebDriverWait(self.driver, 15).until(EC.presence_of_element_located(self.ACTIVE_TERMINAL))