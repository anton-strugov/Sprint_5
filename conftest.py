from uuid import uuid4

import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as exp_conds
from selenium.webdriver.support.wait import WebDriverWait as wd_wait

from locators import Header, LoginModal, RegModal
from config import Config


@pytest.fixture
def drv():
    drv = webdriver.Chrome()
    yield drv
    drv.quit()


@pytest.fixture
def login():

    def _login(driver, email, password):
        driver.get(Config.BASE_URL)
        driver.find_element(*Header.LOGIN_AND_REG_BTN).click()
        wd_wait(driver, Config.TIMEOUT).until(
            exp_conds.visibility_of_element_located(LoginModal.DEFAULT_TITLE)
        )
        driver.find_element(*LoginModal.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginModal.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginModal.LOGIN_BTN).click()

    return _login


@pytest.fixture
def register():

    def _register(driver, email, password):
        driver.get(Config.BASE_URL)
        driver.find_element(*Header.LOGIN_AND_REG_BTN).click()
        wd_wait(driver, Config.TIMEOUT).until(
            exp_conds.element_to_be_clickable(LoginModal.NO_ACC_BTN)
        )
        driver.find_element(*LoginModal.NO_ACC_BTN).click()
        wd_wait(driver, Config.TIMEOUT).until(
            exp_conds.visibility_of_element_located(RegModal.TITLE)
        )
        driver.find_element(*RegModal.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegModal.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*RegModal.SUBMIT_PASSWORD_INPUT).send_keys(
            password,
        )
        driver.find_element(*RegModal.CREATE_ACC_BTN).click()

    return _register


@pytest.fixture
def unique_email():
    return Config.NEW_USER_EMAIL_TEMPLATE.format(uuid4())
