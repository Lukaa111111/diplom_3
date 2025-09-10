import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.common.action_chains import ActionChains

from locators.locators import OrderFeedLocators
from pages.base_page import BasePage

class OrderFeedPage(BasePage):

    @allure.step("Get orders history")
    def get_history_of_orders(self, timeout=10):
        # Ждем появления хотя бы одного элемента в истории
        WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(OrderFeedLocators.order_history_all)
        )
        # Постоянно перезапрашиваем свежий список элементов перед получением текста
        numbers = self.driver.find_elements(*OrderFeedLocators.order_history_all)
        orders_list = []
        for number in numbers:
            # Для каждого элемента получаем текст сразу после поиска
            order_number = number.text
            # Убираем префикс '№' или '#', если он есть
            if order_number.startswith('№') or order_number.startswith('#'):
                order_number = order_number[1:]
            # Также убираем возможные пробелы в начале
            order_number = order_number.strip()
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
            # Ждем кликабельности элемента
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(OrderFeedLocators.order_window_info)
            )
            element.click()
        except (ElementClickInterceptedException, TimeoutException):
            # Если обычный клик не работает, пробуем через ActionChains
            element = self.wait_loading_element(OrderFeedLocators.order_window_info)
            actions = ActionChains(self.driver)
            actions.move_to_element(element).click().perform()

    @allure.step('Check for order info window being visible')
    def check_order_info(self):
        return self.check_element(OrderFeedLocators.orders_info)