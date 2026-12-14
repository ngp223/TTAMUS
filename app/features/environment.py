
import sys
import os
import time
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.support.ui import WebDriverWait
from features.config.test_config import WEBVIEW_CONTEXT

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

APP_PACKAGE = "com.tamus.pos"
APP_ACTIVITY = "com.tamus.pos.MainActivity"
DEVICE_ID = "HA2ATXGT"
POS_ELEMENTS = [
    (AppiumBy.ACCESSIBILITY_ID, "Vista de mesas"),
    (AppiumBy.ACCESSIBILITY_ID, "Reservas"),
    (AppiumBy.ACCESSIBILITY_ID, "Expandir menú"),
    (AppiumBy.ID, "tamus-pos-tam-layout-1")
]
EXPAND_MENU = (AppiumBy.ACCESSIBILITY_ID, "Expandir menú")
SEE_TABLES = (AppiumBy.ACCESSIBILITY_ID, "Vista de mesas")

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

def switch_to_webview(context, timeout=15):
    for _ in range(timeout):
        try:
            if WEBVIEW_CONTEXT in context.driver.contexts:
                context.driver.switch_to.context(WEBVIEW_CONTEXT)
                return True
        except WebDriverException:
            pass
        time.sleep(1)
    return False

def switch_to_native(context):
    context.driver.switch_to.context("NATIVE_APP")

def is_pos_logged_in(context):
    for context_name in ("NATIVE_APP", WEBVIEW_CONTEXT):
        try:
            if context_name == "NATIVE_APP":
                switch_to_native(context)
            elif not switch_to_webview(context, 3):
                continue
            for locator in POS_ELEMENTS:
                try:
                    elements = context.driver.find_elements(*locator)
                    if any(element.is_displayed() for element in elements):
                        print(f"POS detectado mediante: {locator}")
                        return True
                except WebDriverException:
                    continue
        except WebDriverException:
            continue
    switch_to_native(context)
    return False

def ensure_menu_expanded(context):
    switch_to_native(context)
    tables = context.driver.find_elements(*SEE_TABLES)
    if any(element.is_displayed() for element in tables):
        print("Menú lateral ya expandido")
        return
    expand = WebDriverWait(context.driver, 10).until(lambda driver: next((element for element in driver.find_elements(*EXPAND_MENU) if element.is_displayed()), False))
    expand.click()
    WebDriverWait(context.driver, 10).until(lambda driver: any(element.is_displayed() for element in driver.find_elements(*SEE_TABLES)))
    print("Menú lateral expandido")

def close_popups(context):
    try:
        if switch_to_webview(context, 5):
            for locator in [(AppiumBy.CSS_SELECTOR, "div.tam-toast--danger button.tam-toast__close"), (AppiumBy.XPATH, "//*[normalize-space()='ERROR']/following::button[1]")]:
                for button in context.driver.find_elements(*locator):
                    try:
                        if button.is_displayed():
                            button.click()
                    except WebDriverException:
                        continue
    except WebDriverException:
        pass
    finally:
        switch_to_native(context)

def before_scenario(context, scenario):
    print(f"\nINICIO: {scenario.name}")
    context.driver.activate_app(APP_PACKAGE)
    time.sleep(2)
    close_popups(context)
    context.logged_in = is_pos_logged_in(context)
    if context.logged_in:
        print("Usuario ya autenticado dentro del POS")
        ensure_menu_expanded(context)
    else:
        print("No se detecta una sesión activa")

def after_scenario(context, scenario):
    try:
        close_popups(context)
    except WebDriverException:
        pass
    finally:
        switch_to_native(context)

def after_all(context):
    if not hasattr(context, "driver") or not context.driver:
        return
    try:
        switch_to_native(context)
        context.driver.terminate_app(APP_PACKAGE)
    except Exception:
        pass
    try:
        context.driver.quit()
    except Exception:
        pass
