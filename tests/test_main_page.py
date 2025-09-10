import allure
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from static_data.urls import URLS, MainPageURL
from pages.main_page import MainPage, HeaderMainPage

class TestMainPage:

    @allure.title('Check proceeding to constructor')
    @allure.description("""
    1. Go to main SB page;
    2. Click on personal acc button;
    3. Click on Constructor button;
    4. Verify displaying of constructor form.
    """)
    def test_proceeding_to_constructor(self, driver):
        header = HeaderMainPage(driver)
        main_page = MainPage(driver)
        
        # Ждем загрузки страницы
        main_page.wait_for_page_load()
        
        main_page.click_on_personal_account_button_mainpage()
        header.click_on_construction_button_in_header()
        assert main_page.check_constructor_form() and main_page.get_current_url() == MainPageURL.MAIN_URL

    @allure.title('Check proceeding to order feed')
    @allure.description("""
    1. Go to main SB page;
    2. Click on order feed button;
    3. Verify displaying of order feed form.
    """)
    def test_proceeding_to_order_feed(self, driver):
        header = HeaderMainPage(driver)
        main_page = MainPage(driver)
        
        # Ждем загрузки страницы
        main_page.wait_for_page_load()
        
        header.click_on_order_feed_button_in_header()
        assert main_page.check_order_feed_form() and main_page.get_current_url() == (MainPageURL.MAIN_URL + URLS.url_feed)