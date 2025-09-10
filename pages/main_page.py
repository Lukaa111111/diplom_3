import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from locators.locators import MainPageLocators
from locators.locators import HeaderLocators

class HeaderMainPage(BasePage):

    @allure.step("Click on 'Constructor' button")
    def click_on_construction_button_in_header(self, timeout=20):
        self.safe_click(HeaderLocators.constructor_button, timeout)

    @allure.step('Click on "Order feed" button')
    def click_on_order_feed_button_in_header(self, timeout=20):
        self.safe_click(HeaderLocators.order_feed_button, timeout)

    @allure.step('Click on "PersonalProfile" button')
    def click_on_personal_profile_button_in_header(self, timeout=20):
        self.safe_click(HeaderLocators.personal_account_button, timeout)

class MainPage(BasePage):

    @allure.step('Check for constructor form being visible')
    def check_constructor_form(self):
        return self.check_element(MainPageLocators.constructor_form)

    @allure.step('Check for order feed form being visible')
    def check_order_feed_form(self):
        return self.check_element(MainPageLocators.feed_order_form)

    @allure.step('Click on "PersonalAccount" button')
    def click_on_personal_account_button_mainpage(self):
        self.safe_click(MainPageLocators.personal_account_login_button)

    @allure.step('Click on fluorescent bun in constructor')
    def click_on_bun_in_constructor(self):
        # Сначала закрываем возможное модальное окно
        self.close_modal_if_present()
        self.safe_click(MainPageLocators.fluorescent_bun_button)

    @allure.step('Check for informational ingredient popup being displayed')
    def check_bun_info_displayed(self):
        return self.check_element(MainPageLocators.popup_from_ingredient)

    @allure.step('Close informational popup')
    def close_info_popup(self):
        self.safe_click(MainPageLocators.closing_cross_button)

    @allure.step('Check for info popup is closed')
    def check_close_bun_info(self):
        return self.check_is_element_not_visible(MainPageLocators.popup_from_ingredient)

    @allure.step("Check for PlaceOrder button being loaded")
    def wait_place_order_button_visible(self):
        self.wait_loading_element(MainPageLocators.order_place_button)

    @allure.step('Check of order form being displayed')
    def check_order_form_being_displayed(self):
        return self.check_element(MainPageLocators.order_form)

    @allure.step('Add bun to order basket')
    def bun_add_to_basket(self):
        # Закрываем модальное окно перед перетаскиванием
        self.close_modal_if_present()
        self.drag_drop(MainPageLocators.fluorescent_bun_button, MainPageLocators.order_basket)

    @allure.step('Click on "PlaceOrder" button')
    def click_on_place_order_button(self):
        self.safe_click(MainPageLocators.order_place_button)

    @allure.step('Get number of ingredients')
    def get_number_of_ingredients_in_order(self):
        self.wait_loading_element(MainPageLocators.ingredient_counter)
        return self.get_text_from_locator(MainPageLocators.ingredient_counter)

    @allure.step('Create an order')
    def create_an_order(self):
        self.bun_add_to_basket()
        self.click_on_place_order_button()

    @allure.step('Wait for page to load completely')
    def wait_for_page_load(self, timeout=10):
        """Ожидает полной загрузки страницы"""
        self.wait_for_modal_to_disappear(timeout)
        # Дополнительные ожидания для элементов страницы
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.execute_script('return document.readyState') == 'complete'
        )