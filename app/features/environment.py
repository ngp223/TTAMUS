
import sys
import os
import time
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import WebDriverException

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

APP_PACKAGE = "com.tamus.pos"
APP_ACTIVITY = "com.tamus.pos.MainActivity"
DEVICE_ID = "HA2ATXGT"
CHANGE_USER = (AppiumBy.ACCESSIBILITY_ID, "Cambiar usuario")
CLOSE_ERROR_TOAST = (AppiumBy.XPATH, '//*[@text="ERROR"]/following::android.widget.Button[1]')


def before_all(context):
    context.config.stdout_capture = False
    context.all_mode = context.config.userdata.get("all") == "true"
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.udid = DEVICE_ID
    options.app_package = APP_PACKAGE
    options.app_activity = APP_ACTIVITY
    options.no_reset = True
    options.full_reset = False
    context.driver = webdriver.Remote("http://127.0.0.1:4723", options=options)


def is_pos_logged_in(context):
    try:
        elements = context.driver.find_elements(*CHANGE_USER)
        if any(element.is_displayed() for element in elements):
            print("Sesión autenticada detectada mediante Cambiar usuario")
            return True
    except WebDriverException:
        pass
    return False


def close_popups(context):
    try:
        for button in context.driver.find_elements(*CLOSE_ERROR_TOAST):
            try:
                if button.is_displayed():
                    button.click()
            except WebDriverException:
                continue
    except WebDriverException:
        pass


def before_scenario(context, scenario):
    print(f"\nINICIO: {scenario.name}")
    context.driver.activate_app(APP_PACKAGE)
    time.sleep(2)
    close_popups(context)
    context.logged_in = is_pos_logged_in(context)
    if context.logged_in:
        print("Usuario ya autenticado dentro del POS")
    else:
        print("No se detecta una sesión activa")


def after_scenario(context, scenario):
    close_popups(context)


def after_all(context):
    if not hasattr(context, "driver") or not context.driver:
        return
    try:
        context.driver.terminate_app(APP_PACKAGE)
    except Exception:
        pass
    try:
        context.driver.quit()
    except Exception:
        pass
