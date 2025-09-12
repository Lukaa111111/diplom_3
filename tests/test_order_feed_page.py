import allure
import pytest

from static_data.urls import URLS, MainPageURL
from pages.main_page import MainPage, HeaderMainPage
from pages.order_feed_page import OrderFeedPage

class TestOrderFeedPage:

    @allure.title('Check order feed functionality')
    @allure.description("""
    1. Go to main SB page;
    2. Click on order feed button;
    3. Verify displaying of order feed form;
    4. Check orders history;
    5. Check orders in progress.
    """)
    def test_order_feed_functionality(self, driver):
        header = HeaderMainPage(driver)
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)
        
        # Ждем загрузки страницы
        main_page.wait_for_page_load()
        
        header.click_on_order_feed_button_in_header()
        assert main_page.check_order_feed_form()
        assert main_page.get_current_url() == (MainPageURL.MAIN_URL + URLS.url_feed)
        
        # Проверяем функциональность ленты заказов
        orders_history = order_feed_page.get_history_of_orders()
        assert len(orders_history) > 0, "Orders history should not be empty"
        
        orders_in_progress = order_feed_page.get_orders_in_progress()
        assert orders_in_progress is not None, "Should be able to get orders in progress"

    @allure.title('Check order details window')
    @allure.description("""
    1. Go to order feed page;
    2. Click on order;
    3. Verify order details window is displayed.
    """)
    def test_order_details_window(self, driver):
        header = HeaderMainPage(driver)
        order_feed_page = OrderFeedPage(driver)
        
        header.click_on_order_feed_button_in_header()
        order_feed_page.click_on_order()
        assert order_feed_page.check_order_info(), "Order info window should be visible"
