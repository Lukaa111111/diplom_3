import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

from static_data.urls import MainPageURL, Endpoints
from static_data.ingredients import Ingredients
from pages.main_page import MainPage, HeaderMainPage
from pages.login_page import LoginPage
from helpers.data_user import PersonData

@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    if request.param == 'chrome':
        # Настройки для Chrome
        chrome_options = Options()
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--window-size=1920,1080')
        chrome_options.add_argument('--start-maximized')
        
        # Используем webdriver-manager для автоматической загрузки правильной версии
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
    elif request.param == 'firefox':
        # Настройки для Firefox
        firefox_options = FirefoxOptions()
        firefox_options.add_argument('--width=1920')
        firefox_options.add_argument('--height=1080')
        
        # Используем webdriver-manager для Firefox
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=firefox_options)
    
    # Переходим на главную страницу
    driver.get(MainPageURL.MAIN_URL)
    
    yield driver
    driver.quit()

# Остальные фикстуры остаются без изменений
@pytest.fixture
def create_user():
    payload = PersonData.create_correct_user_data()
    response = requests.post(MainPageURL.MAIN_URL + Endpoints.CREATE_USER, data=payload)
    yield payload, response
    token = response.json()['accessToken']
    header = {'Authorization': token}
    requests.delete(MainPageURL.MAIN_URL + Endpoints.DELETE_USER, headers=header)

@pytest.fixture
def create_new_order(create_user):
    token = create_user[1].json()['accessToken']
    header = {"Authorization": token}
    ingredients = Ingredients.correct_ingredients_data
    response = requests.post(MainPageURL.MAIN_URL + Endpoints.CREATE_ORDER, headers=header, data=ingredients)
    return response.json()['order']['number']

@pytest.fixture
def login_user(driver, create_user):
    user_data = create_user[0]
    header_page = HeaderMainPage(driver)
    login_page = LoginPage(driver)
    main_page = MainPage(driver)
    
    # Ждем загрузки страницы через базовый класс
    main_page.wait_for_page_load()
    
    header_page.click_on_personal_profile_button_in_header()
    login_page.authorization(user_data['email'], user_data['password'])
    main_page.wait_place_order_button_visible()
