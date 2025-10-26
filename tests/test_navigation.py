import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import *


class TestNavigation:
    def test_navigate_to_personal_account(self, driver, user_credentials):
        """Переход в личный кабинет по клику на 'Личный кабинет'"""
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
        
        email_input.send_keys(user_credentials["email"])
        password_input.send_keys(user_credentials["password"])
        login_button.click()
        
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(ORDER_BUTTON)
        )
        
        personal_account_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)
        )
        personal_account_button.click()
        
        profile_text = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(PROFILE_LINK)
        )
        
        assert profile_text.is_displayed()

    def test_navigate_from_profile_to_constructor_via_button(self, driver, user_credentials):
        """Переход из личного кабинета в конструктор через кнопку 'Конструктор'"""
    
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
        
        email_input.send_keys(user_credentials["email"])
        password_input.send_keys(user_credentials["password"])
        login_button.click()
        
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(ORDER_BUTTON)
        )
        
        personal_account_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)
        )
        personal_account_button.click()
        
        constructor_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(CONSTRUCTOR_BUTTON)
        )
        constructor_button.click()
        
        order_button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(ORDER_BUTTON)
        )
        
        assert order_button.is_displayed()

    def test_navigate_from_profile_to_constructor_via_logo(self, driver, user_credentials):
        """Переход из личного кабинета в конструктор через логотип"""
    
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
        
        email_input.send_keys(user_credentials["email"])
        password_input.send_keys(user_credentials["password"])
        login_button.click()
        
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(ORDER_BUTTON)
        )
        
        personal_account_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)
        )
        personal_account_button.click()
        
        logo = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LOGO)
        )
        logo.click()
        
        order_button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(ORDER_BUTTON)
        )
        
        assert order_button.is_displayed()

    def test_logout_from_personal_account(self, driver, user_credentials):
        """Выход из аккаунта по кнопке 'Выйти' в личном кабинете"""
    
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
        
        email_input.send_keys(user_credentials["email"])
        password_input.send_keys(user_credentials["password"])
        login_button.click()
        
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(ORDER_BUTTON)
        )
        
        personal_account_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)
        )
        personal_account_button.click()
        
        logout_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LOGOUT_BUTTON)
        )
        logout_button.click()
        
        login_title = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(LOGIN_PAGE_TITLE)
        )
        
        assert "Вход" in login_title.text