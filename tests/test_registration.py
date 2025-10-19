import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import *


class TestRegistration:
    def test_successful_registration_with_valid_data(self, driver, test_data):
        """Успешная регистрация с валидными данными"""
        driver.get("https://stellarburgers.education-services.ru/")
        
        login_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LOGIN_BUTTON_MAIN)
        )
        login_button.click()
        
        register_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(REGISTER_LINK)
        )
        register_link.click()
        
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(REGISTER_PAGE_TITLE)
        )
        
        name_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(REGISTER_NAME_INPUT)
        )
        email_input = driver.find_element(*REGISTER_EMAIL_INPUT)
        password_input = driver.find_element(*REGISTER_PASSWORD_INPUT)
        
        name_input.send_keys(test_data["name"])
        email_input.send_keys(test_data["email"])
        password_input.send_keys(test_data["password"])
        
        register_button = driver.find_element(*REGISTER_BUTTON)
        register_button.click()
        
        login_title = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(LOGIN_PAGE_TITLE)
        )
        
        assert "Вход" in login_title.text

    def test_registration_error_with_short_password(self, driver, test_data):
        """Ошибка при регистрации с коротким паролем"""
        driver.get("https://stellarburgers.education-services.ru/")
        
        login_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(LOGIN_BUTTON_MAIN)
        )
        login_button.click()
        
        register_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(REGISTER_LINK)
        )
        register_link.click()
        
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(REGISTER_PAGE_TITLE)
        )
        
        name_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(REGISTER_NAME_INPUT)
        )
        email_input = driver.find_element(*REGISTER_EMAIL_INPUT)
        password_input = driver.find_element(*REGISTER_PASSWORD_INPUT)
        
        name_input.send_keys(test_data["name"])
        email_input.send_keys(test_data["email"])
        password_input.send_keys("12345")
        
        register_button = driver.find_element(*REGISTER_BUTTON)
        register_button.click()
        
        error_message = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(PASSWORD_ERROR)
        )
        
        assert error_message.is_displayed()
        assert "Некорректный пароль" in error_message.text