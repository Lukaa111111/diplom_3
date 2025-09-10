import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from locators.locators import AuthPageLocators

class LoginPage(BasePage):

    @allure.step('Sending keys to "Email" field')
    def send_keys_to_email_field(self, email, timeout=20):
        self.send_keys_into_field(AuthPageLocators.email_input_field, email, timeout)

    @allure.step('Sending keys to "Password" field')
    def send_keys_to_password_field(self, password, timeout=20):
        self.send_keys_into_field(AuthPageLocators.password_input_field, password, timeout)

    @allure.step('Click on "Login" button')
    def click_on_login_button(self, timeout=20):
        self.click_on_button(AuthPageLocators.login_account_button, timeout)

    @allure.step('Authorization')
    def authorization(self, email, password):
        self.send_keys_to_email_field(email)
        self.send_keys_to_password_field(password)
        self.click_on_login_button()

    @allure.step('Click on "Recovery" button')
    def click_on_recovery_button(self, timeout=20):
        self.click_on_button(AuthPageLocators.recovery_button, timeout)

    @allure.step("Check for login form")
    def check_presence_of_auth_form(self, timeout=20):
        return self.check_element(AuthPageLocators.authorization_form, timeout)