from datetime import datetime
from appium.webdriver.common.appiumby import AppiumBy
from features.config.test_config import TEST_PASSWORD,TEST_PASSWORD_TERMINAL, WAIT_TIMEOUT
from features.pages.base_page import BasePage
import time


class RegisterPage(BasePage):
    CLICK_CREATE_ACCOUNT = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Crear cuenta")')
    USER = BasePage.by_id("auth-reg-company-name")
    EMAIL = BasePage.by_id("auth-reg-email")
    PASSWORD = BasePage.by_id("auth-reg-password")
    REPEAT_PASSWORD = BasePage.by_id("auth-reg-password-confirm")
    EMAIL_TERMINAL = BasePage.by_id("auth-reg-terminal-email")
    PASSWORD_TERMINAL = BasePage.by_id("auth-reg-terminal-password")
    REPEAT_PASSWORD_TERMINAL = BasePage.by_id("auth-reg-terminal-password-confirm")
    BUSINESS_TYPE = BasePage.by_id("business-type-hosteleria")
    BRAND = BasePage.by_id("auth-reg-brand-0-name")
    NAME = BasePage.by_id("auth-reg-restaurant-0-name")
    PROVINCE = BasePage.by_id("auth-reg-restaurant-0-province-span-tam-select__value-1")
    CITY = BasePage.by_id("auth-reg-restaurant-0-province-opt-6")
    CONTINUE = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Continuar")')
    LEGAL_NAME = BasePage.by_id("auth-reg-corporation-0-legal-name")
    PLAN = BasePage.by_id("auth-reg-plan-basic")
    ADMIN = BasePage.by_id("auth-reg-admin-name")
    EMAIL_ADMIN = BasePage.by_id("auth-reg-admin-email")
    PIN = BasePage.by_id("auth-reg-admin-pin")
    CREATE_ACCOUNT_LOGIN = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Crear cuenta y entrar")')
    SALES = (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("VENTAS")')

    def __init__(self, driver):
        super().__init__(driver)
        self.create_user = None
        self.create_email = None
        self.password_create = None
        self.create_admin = None
        self.initial_admin = None
        self.create_email_terminal = None
        self.password_create_terminal = None
        self.create_admin_terminal = None
        self.initial_admin_terminal = None

    def click_create_account(self):
        self.click(self.CLICK_CREATE_ACCOUNT)

    def fill_mandatory_fields(self):
        password = TEST_PASSWORD
        password_terminal = TEST_PASSWORD_TERMINAL
        hour_date = datetime.now().strftime('%d%m%Y%H%M%S')
        user = f"UsuarioQA_{hour_date}"
        email = f"{user}@sharklasers.com"
        comercial_name = f"NombreComercialQA_{hour_date}"
        comercial_brand = f"NombreMarcaQA_{hour_date}"
        legal_name = f"RazonSocialQA_{hour_date}"
        admin = f"AdministradorQA_{hour_date}"
        admin_terminal = f"AdministradorTerminalQA_{hour_date}"
        email_admin = f"{admin}@sharklasers.com"
        email_terminal = f"{admin_terminal}@sharklasers.com"
        self.create_user = user
        self.create_email = email
        self.password_create = password
        self.create_admin = admin
        self.create_email_terminal = email_terminal
        self.password_create_terminal = password_terminal
        self.create_admin_terminal = admin_terminal
        self.initial_admin = admin[0]
        self.initial_admin_terminal = admin[0]
        self.write(self.USER, comercial_name)
        self.write(self.EMAIL, email)
        self.write(self.PASSWORD, password)
        self.write(self.REPEAT_PASSWORD, password)
        self.write(self.EMAIL_TERMINAL, email_terminal)
        self.write(self.PASSWORD_TERMINAL, password_terminal)
        self.write(self.REPEAT_PASSWORD_TERMINAL, password_terminal)
        self.click(self.BUSINESS_TYPE)
        self.scroll_text_any("Continuar")
        self.click(self.CONTINUE)
        self.write(self.BRAND, comercial_brand)
        self.write(self.NAME, comercial_name)
        self.click(self.PROVINCE)
        self.click(self.CITY)
        self.click(self.CONTINUE)
        self.write(self.LEGAL_NAME, legal_name)
        self.click(self.CONTINUE)
        self.click(self.PLAN)
        self.click(self.CONTINUE)
        self.write(self.ADMIN, admin)
        self.write(self.EMAIL_ADMIN, email_admin)
        self.write(self.PIN, "DemoQA1234!")
        self.click(self.CREATE_ACCOUNT_LOGIN)
        time.sleep(2)

    def verify_user(self):
        self.wait_visibility(self.SALES, timeout=WAIT_TIMEOUT)
