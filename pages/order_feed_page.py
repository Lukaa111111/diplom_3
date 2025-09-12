import allure
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException

from locators.locators import OrderFeedLocators
from pages.base_page import BasePage

class OrderFeedPage(BasePage):

    @allure.step("Get orders history")
    def get_history_of_orders(self):
        numbers = self.get_text(OrderFeedLocators.order_history_all)
        orders_list = []
        for number in numbers:
            order_number = number.text[2:]
            orders_list.append(order_number)
        return orders_list

    @allure.step('Get processed orders')
    def get_orders_in_progress(self):
        numbers = self.get_text(OrderFeedLocators.counter_of_orders_in_progress)
        orders_list = []
        for number in numbers:
            order_number = number.text[1:]
            orders_list.append(order_number)
        return orders_list

    @allure.step('Get number of orders')
    def check_orders_counter(self, locator):
        element = self.wait_loading_element(locator)
        return element.text

    @allure.step('Click on order from order feed')
    def click_on_order(self, timeout=10):
        try:
            # Используем метод из базового класса
            element = self.wait_for_element_to_be_clickable(OrderFeedLocators.order_window_info, timeout)
            element.click()
        except (ElementClickInterceptedException, TimeoutException):
            # Используем метод из базового класса
            element = self.wait_loading_element(OrderFeedLocators.order_window_info)
            self.action_chains_click(element)

    @allure.step('Check for order info window being visible')
    def check_order_info(self):
        return self.check_element(OrderFeedLocators.orders_info)