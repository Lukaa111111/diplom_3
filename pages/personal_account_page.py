import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators.locators import PersonalProfileLocators
from pages.base_page import BasePage

class PersonalProfilePage(BasePage):

    @allure.step('Click on "Orders history" button')
    def click_on_orders_history_button(self, timeout=20):
        self.click_on_button(PersonalProfileLocators.order_history_button, timeout)

    @allure.step("Click on 'Exit' button")
    def click_on_exit_button(self, timeout=20):
        self.click_on_button(PersonalProfileLocators.exit_button, timeout)

    @allure.step("Check for 'Orders history' being displayed")
    def check_order_history_form(self, timeout=20):
        return self.check_element(PersonalProfileLocators.order_history_form, timeout)

    @allure.step('Check personal profile page form is visible')
    def check_personal_profile_visible(self, timeout=20):
        return self.check_element(PersonalProfileLocators.profile_form, timeout)