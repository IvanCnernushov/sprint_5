import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import *


class TestLogin:
    def test_login_via_main_page_login_button(self, driver, user_credentials):
        """Вход через кнопку 'Войти в аккаунт' на главной странице"""
        driver.get("https://stellarburgers.education-services.ru/")
        
        login_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LOGIN_BUTTON_MAIN)
        )
        login_button.click()
        
        email_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(LOGIN_EMAIL_INPUT)
        )
        password_input = driver.find_element(*LOGIN_PASSWORD_INPUT)
        login_submit_button = driver.find_element(*LOGIN_BUTTON)
        
        email_input.send_keys(user_credentials["email"])
        password_input.send_keys(user_credentials["password"])
        login_submit_button.click()
        
        order_button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(ORDER_BUTTON)
        )
        
        assert order_button.is_displayed()

    def test_login_via_personal_account_button(self, driver, user_credentials):
        """Вход через кнопку 'Личный кабинет'"""
        driver.get("https://stellarburgers.education-services.ru/")
        
        personal_account_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)
        )
        personal_account_button.click()
        
        email_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(LOGIN_EMAIL_INPUT)
        )
        password_input = driver.find_element(*LOGIN_PASSWORD_INPUT)
        login_submit_button = driver.find_element(*LOGIN_BUTTON)
        
        email_input.send_keys(user_credentials["email"])
        password_input.send_keys(user_credentials["password"])
        login_submit_button.click()
        
        order_button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(ORDER_BUTTON)
        )
        
        assert order_button.is_displayed()

    def test_login_via_register_form_login_button(self, driver, user_credentials):
        """Вход через кнопку в форме регистрации"""
        driver.get("https://stellarburgers.education-services.ru/")
        
        login_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LOGIN_BUTTON_MAIN)
        )
        login_button.click()
        
        register_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(REGISTER_LINK)
        )
        register_link.click()
        
        login_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(RECOVER_LOGIN_LINK)
        )
        login_link.click()
        
        email_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(LOGIN_EMAIL_INPUT)
        )
        password_input = driver.find_element(*LOGIN_PASSWORD_INPUT)
        login_submit_button = driver.find_element(*LOGIN_BUTTON)
        
        email_input.send_keys(user_credentials["email"])
        password_input.send_keys(user_credentials["password"])
        login_submit_button.click()
        
        order_button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(ORDER_BUTTON)
        )
        
        assert order_button.is_displayed()

    def test_login_via_password_recovery_form_login_button(self, driver, user_credentials):
        """Вход через кнопку в форме восстановления пароля"""
        driver.get("https://stellarburgers.education-services.ru/")
        
        login_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LOGIN_BUTTON_MAIN)
        )
        login_button.click()
        
        recover_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(RECOVER_PASSWORD_LINK)
        )
        recover_link.click()
        
        login_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(RECOVER_LOGIN_LINK)
        )
        login_link.click()
        
        email_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(LOGIN_EMAIL_INPUT)
        )
        password_input = driver.find_element(*LOGIN_PASSWORD_INPUT)
        login_submit_button = driver.find_element(*LOGIN_BUTTON)
        
        email_input.send_keys(user_credentials["email"])
        password_input.send_keys(user_credentials["password"])
        login_submit_button.click()
        
        order_button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(ORDER_BUTTON)
        )
        
        assert order_button.is_displayed()