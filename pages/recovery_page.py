import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from locators.locators import RecoverPageLocators

class RecoveryPage(BasePage):
    
    @allure.step('Check for password recovery form')
    def check_recovery_form(self, timeout=20):
        return self.check_element(RecoverPageLocators.recover_form_text, timeout)

    @allure.step('Send keys to "Email" input form')
    def send_keys_to_email_field(self, email, timeout=20):
        self.send_keys_into_field(RecoverPageLocators.email_input_field, email, timeout)

    @allure.step('Send keys to "Password" input form')
    def send_keys_to_password_field(self, password, timeout=20):
        self.send_keys_into_field(RecoverPageLocators.new_password_input_field, password, timeout)

    @allure.step('Click on "Recover" button')
    def click_on_recovery_button(self, timeout=20):
        self.click_on_button(RecoverPageLocators.recover_button, timeout)

    @allure.step('Check of "Save" button being displayed')
    def save_button_check(self, timeout=20):
        return self.check_element(RecoverPageLocators.save_button, timeout)

    @allure.step("Check for highlighting of Password field")
    def check_field_password_is_active(self, password, timeout=20):
        self.send_keys_to_password_field(password, timeout)
        self.click_on_button(RecoverPageLocators.show_password_button, timeout)
        return self.check_element(RecoverPageLocators.password_input_field_active, timeout)

