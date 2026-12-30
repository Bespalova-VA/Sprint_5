import pytest
import random
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions


from selenium import webdriver 

from locators import BTN_LOGIN_REGISTRATION, POPUP_SHELL, BTN_NO_ACCOUNT, FIELD_EMAIL, FIELD_PASSWORD, FIELD_SUBMIT_PASSWORD, BTN_CREATE_ACCOUNT, USER_NAME, USER_AVATAR, ERROR_MESSAGE_EMAIL, ERROR_RED_EMAIL, ERROR_RED_PASSWORD, ERROR_RED_SUBMIT_PASSWORD, BTN_LOG_OUT


class TestUserRegistration:

    def test_register_new_user(self, driver): 
        driver.find_element(*BTN_LOGIN_REGISTRATION).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(POPUP_SHELL))
        driver.find_element(*BTN_NO_ACCOUNT).click()
        
        new_name = f"test{random.randint(100, 999)}@yandex.ru"
        password = "11111"
        driver.find_element(*FIELD_EMAIL).send_keys(new_name)
        driver.find_element(*FIELD_PASSWORD).send_keys(password)
        driver.find_element(*FIELD_SUBMIT_PASSWORD).send_keys(password)
        driver.find_element(*BTN_CREATE_ACCOUNT).click()
        
        user_name = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(USER_NAME))
        user_avatar = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(USER_AVATAR))
        assert user_avatar.is_displayed()
        assert user_name.text == "User."


    def test_register_invalid_email(self, driver): 
        driver.find_element(*BTN_LOGIN_REGISTRATION).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(POPUP_SHELL))
        driver.find_element(*BTN_NO_ACCOUNT).click()
        
        new_name = f"test{random.randint(100, 999)}"
        driver.find_element(*FIELD_EMAIL).send_keys(new_name)
        driver.find_element(*BTN_CREATE_ACCOUNT).click()

        error = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(ERROR_MESSAGE_EMAIL))
        assert error.text == "Ошибка"
        red_field_email = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(ERROR_RED_EMAIL))
        red_field_password = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(ERROR_RED_PASSWORD))
        red_field_submitPassword = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(ERROR_RED_SUBMIT_PASSWORD)) 
        assert red_field_email.value_of_css_property("border-color") == "rgb(255, 105, 114)"
        assert red_field_password.value_of_css_property("border-color") == "rgb(255, 105, 114)"
        assert red_field_submitPassword.value_of_css_property("border-color") == "rgb(255, 105, 114)"


    def test_register_existing_user(self, driver):  
        driver.find_element(*BTN_LOGIN_REGISTRATION).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(POPUP_SHELL))
        driver.find_element(*BTN_NO_ACCOUNT).click()
        
        new_name = f"test{random.randint(100, 999)}@yandex.ru"
        password = "11111"
        name = new_name
        driver.find_element(*FIELD_EMAIL).send_keys(new_name)
        driver.find_element(*FIELD_PASSWORD).send_keys(password)
        driver.find_element(*FIELD_SUBMIT_PASSWORD).send_keys(password)
        driver.find_element(*BTN_CREATE_ACCOUNT).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(USER_NAME))
        driver.find_element(*BTN_LOG_OUT).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(BTN_LOGIN_REGISTRATION))

        driver.find_element(*BTN_LOGIN_REGISTRATION).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(POPUP_SHELL))
        driver.find_element(*BTN_NO_ACCOUNT).click()

        driver.find_element(*FIELD_EMAIL).send_keys(name)
        driver.find_element(*FIELD_PASSWORD).send_keys(password)
        driver.find_element(*FIELD_SUBMIT_PASSWORD).send_keys(password)
        driver.find_element(*BTN_CREATE_ACCOUNT).click()

        error = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(ERROR_MESSAGE_EMAIL))
        assert error.text == "Ошибка"
        red_field_email = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(ERROR_RED_EMAIL))
        red_field_password = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(ERROR_RED_PASSWORD))
        red_field_submitPassword = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(ERROR_RED_SUBMIT_PASSWORD)) 
        assert red_field_email.value_of_css_property("border-color") == "rgb(255, 105, 114)"
        assert red_field_password.value_of_css_property("border-color") == "rgb(255, 105, 114)"
        assert red_field_submitPassword.value_of_css_property("border-color") == "rgb(255, 105, 114)"
        