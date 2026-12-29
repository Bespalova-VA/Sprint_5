import pytest
import random
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions


from selenium import webdriver 

from locators import BTN_LOGIN_REGISTRATION, POPUP_SHELL, BTN_NO_ACCOUNT, BTN_LOG_IN, BTN_LOG_OUT, FIELD_EMAIL, FIELD_PASSWORD, FIELD_SUBMIT_PASSWORD, BTN_CREATE_ACCOUNT, USER_NAME, USER_AVATAR

def test_user_login(driver): 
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
    driver.find_element(*FIELD_EMAIL).send_keys(name)
    driver.find_element(*FIELD_PASSWORD).send_keys(password)
    driver.find_element(*BTN_LOG_IN).click()

    user_name = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(USER_NAME))
    user_avatar = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(USER_AVATAR))
    assert user_avatar.is_displayed()
    assert user_name.text == "User."
 