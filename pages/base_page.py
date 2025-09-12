from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException, ElementClickInterceptedException
from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 20)

    def get_current_url(self):
        return self.driver.current_url

    def wait_loading_element(self, locator, timeout=20):
        return WebDriverWait(self.driver, timeout).until(ec.visibility_of_element_located(locator))

    def send_keys_into_field(self, locator, text, timeout=20):
        element = WebDriverWait(self.driver, timeout).until(ec.element_to_be_clickable(locator))
        element.clear()
        element.send_keys(text)

    def click_on_button(self, locator, timeout=20):
        try:
            element = WebDriverWait(self.driver, timeout).until(ec.element_to_be_clickable(locator))
            element.click()
        except (StaleElementReferenceException, ElementClickInterceptedException):
            self.close_modal_if_present()
            element = WebDriverWait(self.driver, timeout).until(ec.element_to_be_clickable(locator))
            element.click()

    def check_element(self, locator, timeout=20):
        self.wait_loading_element(locator, timeout)
        return self.driver.find_element(*locator)

    def get_text(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(ec.visibility_of_all_elements_located(locator))
        return self.driver.find_elements(*locator)

    def drag_drop(self, element_first, element_second, timeout=20):
        ingredient = self.wait_loading_element(element_first, timeout)
        basket = self.wait_loading_element(element_second, timeout)
        actions = ActionChains(self.driver)
        actions.drag_and_drop(ingredient, basket).perform()

    def check_is_element_not_visible(self, locator, timeout=5):
        WebDriverWait(self.driver, timeout).until(ec.invisibility_of_element_located(locator))
        return True

    def get_text_from_locator(self, locator, timeout=20):
        element = WebDriverWait(self.driver, timeout).until(ec.visibility_of_element_located(locator))
        return element.text

    def click_after_wait(self, locator, timeout=20):
        element = WebDriverWait(self.driver, timeout).until(ec.element_to_be_clickable(locator))
        element.click()

    def close_modal_if_present(self, timeout=5):
        modal_locator = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]")
        close_button_locator = (By.XPATH, "//button[contains(@class, 'Modal_modal__close_modified__3V5tM')]")
        
        try:
            modal = WebDriverWait(self.driver, timeout).until(
                ec.visibility_of_element_located(modal_locator)
            )
            close_button = WebDriverWait(self.driver, timeout).until(
                ec.element_to_be_clickable(close_button_locator)
            )
            close_button.click()
            WebDriverWait(self.driver, timeout).until(
                ec.invisibility_of_element_located(modal_locator)
            )
        except (TimeoutException, ElementClickInterceptedException):
            pass

    def safe_click(self, locator, timeout=20):
        try:
            element = WebDriverWait(self.driver, timeout).until(
                ec.element_to_be_clickable(locator)
            )
            element.click()
        except ElementClickInterceptedException:
            self.close_modal_if_present()
            element = WebDriverWait(self.driver, timeout).until(
                ec.element_to_be_clickable(locator)
            )
            element.click()

    def wait_for_modal_to_disappear(self, timeout=10):
        modal_locator = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]")
        try:
            WebDriverWait(self.driver, timeout).until(
                ec.invisibility_of_element_located(modal_locator)
            )
        except TimeoutException:
            pass

    def wait_for_page_load(self, timeout=20):
        """Ожидает полной загрузки страницы"""
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.execute_script('return document.readyState') == 'complete'
        )
        self.wait_for_modal_to_disappear(timeout)

    # Добавляем новые методы для замены прямых обращений к WebDriverWait
    def wait_for_element_to_be_clickable(self, locator, timeout=20):
        return WebDriverWait(self.driver, timeout).until(
            ec.element_to_be_clickable(locator)
        )

    def wait_for_visibility_of_element(self, locator, timeout=20):
        return WebDriverWait(self.driver, timeout).until(
            ec.visibility_of_element_located(locator)
        )

    def wait_for_visibility_of_all_elements(self, locator, timeout=20):
        return WebDriverWait(self.driver, timeout).until(
            ec.visibility_of_all_elements_located(locator)
        )

    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    def action_chains_click(self, element):
        actions = ActionChains(self.driver)
        actions.move_to_element(element).click().perform()
