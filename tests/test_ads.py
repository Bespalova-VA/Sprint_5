import pytest
import random
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions


from selenium import webdriver 

from locators import BTN_PLACE_AN_AD, BTN_POST_AD_AUTH_REQUIRED, BTN_NO_ACCOUNT, FIELD_EMAIL, FIELD_PASSWORD, FIELD_SUBMIT_PASSWORD, BTN_CREATE_ACCOUNT, USER_NAME, USER_AVATAR, NEW_AD, NAME_AD, PRODUCT_DESCRIPTION, PRICE, DROPDOWN_CATEGORY, CATEGORY_OPTION_BOOKS, DROPDOWN_CITY, CITY_OPTION_NOVOSIBIRSK, RBTN_CONDITION_USED, BTN_PUBLISH, BLOCK_MY_ADS, PUBLISH_MY_AD, BTN_APPLY


class TestCreateAds:

    def test_create_ad_without_login(self, driver):
        driver.find_element(*BTN_PLACE_AN_AD).click()
        assert WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(BTN_POST_AD_AUTH_REQUIRED)).is_displayed()
        assert driver.find_element(*BTN_POST_AD_AUTH_REQUIRED).text == "Чтобы разместить объявление, авторизуйтесь" 


    def test_create_ad_by_authorized_user(self, driver): 
        driver.find_element(*BTN_PLACE_AN_AD).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(BTN_POST_AD_AUTH_REQUIRED))
        driver.find_element(*BTN_NO_ACCOUNT).click()

        new_name = f"test{random.randint(100, 999)}@yandex.ru"
        password = "11111"
        driver.find_element(*FIELD_EMAIL).send_keys(new_name)
        driver.find_element(*FIELD_PASSWORD).send_keys(password)
        driver.find_element(*FIELD_SUBMIT_PASSWORD).send_keys(password)
        driver.find_element(*BTN_CREATE_ACCOUNT).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(USER_NAME))
        driver.find_element(*BTN_PLACE_AN_AD).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(NEW_AD))

        title = "Книга Алиса в Стране чудес"
        driver.find_element(*NAME_AD).send_keys(title)
        driver.find_element(*PRODUCT_DESCRIPTION).send_keys("Подарочное издание большого формата с завораживающими иллюстрациями французской художницы Изабель Симлер. Текст представлен в классическом переводе Нины Демуровой. Твёрдый переплёт. Для детей от 8 лет.")
        driver.find_element(*PRICE).send_keys(1000)
        driver.find_element(*DROPDOWN_CATEGORY).click()

        option_books = WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(CATEGORY_OPTION_BOOKS))
        option_books.click()
        driver.find_element(*DROPDOWN_CITY).click()
        option_novosibirsk = WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(CITY_OPTION_NOVOSIBIRSK))
        option_novosibirsk.click()
        driver.find_element(*RBTN_CONDITION_USED).click()
        driver.find_element(*BTN_PUBLISH).click()

        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(BTN_APPLY))
        driver.find_element(*USER_AVATAR).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(BLOCK_MY_ADS))

        publish_my_ad = driver.find_element(*PUBLISH_MY_AD)
        driver.execute_script("arguments[0].scrollIntoView();", publish_my_ad) 
        assert publish_my_ad.is_displayed() 
        assert publish_my_ad.text == title
