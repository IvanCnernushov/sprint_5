import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import *


class TestConstructor:
    def test_switch_to_buns_section(self, driver, user_credentials):
        """Переключение на раздел 'Булки' в конструкторе"""
        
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
        
        
        active_section = driver.find_element(*ACTIVE_SECTION)
        assert "Булки" in active_section.text

    def test_switch_to_sauces_section(self, driver, user_credentials):
        """Переключение на раздел 'Соусы' в конструкторе"""
        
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
        
        sauces_section = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(SAUCES_SECTION)
        )
        sauces_section.click()
        
        active_section = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(ACTIVE_SECTION)
        )
        
        assert "Соусы" in active_section.text

    def test_switch_to_fillings_section(self, driver, user_credentials):
        """Переключение на раздел 'Начинки' в конструкторе"""
        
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
        
        fillings_section = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(FILLINGS_SECTION)
        )
        fillings_section.click()
        
        active_section = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(ACTIVE_SECTION)
        )
        
        assert "Начинки" in active_section.text