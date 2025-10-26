import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from utils.data import generate_email, generate_password, generate_name
from locators import *


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser to run tests: chrome")


@pytest.fixture
def driver(request):
    browser_name = request.config.getoption("--browser")
    
    if browser_name == "chrome":
        options = ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
    else:
        raise pytest.UsageError("--browser should be chrome")
    
    driver.implicitly_wait(10)
    
    yield driver
    
    driver.quit()


@pytest.fixture
def test_data():
    """Фикстура для генерации тестовых данных"""
    return {
        "name": generate_name(),
        "email": generate_email(),
        "password": generate_password(6)
    }


@pytest.fixture
def user_credentials():
    """Фикстура с существующими учетными данными для тестов логина"""
    return {
        "email": "ivan_chernyshov_33_123@ya.ru",
        "password": "Password123"
    }
def login_user(driver, email, password):
    """Функция для авторизации пользователя"""
    driver.get("https://stellarburgers.education-services.ru/")
    
    personal_account_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)
    )
    personal_account_button.click()
    
    email_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(LOGIN_EMAIL_INPUT)
    )
    password_input = driver.find_element(*LOGIN_PASSWORD_INPUT)
    login_button = driver.find_element(*LOGIN_BUTTON)
    
    email_input.send_keys(email)
    password_input.send_keys(password)
    login_button.click()
    
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(ORDER_BUTTON)
    )