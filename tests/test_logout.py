import pytest
import random
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions


from selenium import webdriver 

from locators import BTN_LOGIN_REGISTRATION, POPUP_SHELL, BTN_NO_ACCOUNT, BTN_LOG_OUT, FIELD_EMAIL, FIELD_PASSWORD, FIELD_SUBMIT_PASSWORD, BTN_CREATE_ACCOUNT, USER_NAME, USER_AVATAR

def test_user_logout(driver): 
    driver.find_element(*BTN_LOGIN_REGISTRATION).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(POPUP_SHELL))
    driver.find_element(*BTN_NO_ACCOUNT).click()
    
    new_name = f"test{random.randint(100, 999)}@yandex.ru"
    password = "11111"
    driver.find_element(*FIELD_EMAIL).send_keys(new_name)
    driver.find_element(*FIELD_PASSWORD).send_keys(password)
    driver.find_element(*FIELD_SUBMIT_PASSWORD).send_keys(password)
    driver.find_element(*BTN_CREATE_ACCOUNT).click()

    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(USER_NAME))
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(USER_AVATAR))
    driver.find_element(*BTN_LOG_OUT).click()

    login_registration = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(BTN_LOGIN_REGISTRATION))
    assert len(driver.find_elements(*USER_AVATAR)) == 0
    assert len(driver.find_elements(*USER_NAME)) == 0
    assert login_registration.is_displayed()
