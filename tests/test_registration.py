from selenium.webdriver.support import expected_conditions as exp_conds
from selenium.webdriver.support.wait import WebDriverWait as wd_wait
import pytest

from locators import Utils, Header, RegModal
from config import Config


class TestRegistration:
    def test_registration_correct_email(self, drv, register, unique_email):
        register(drv, unique_email, Config.TEST_USER_PASS)
        wd_wait(drv, Config.TIMEOUT).until(
            exp_conds.visibility_of_element_located(Header.LOGOUT_BTN)
        )

        assert drv.current_url == Config.BASE_URL
        assert drv.find_element(*Header.AVATAR).is_displayed()
        assert (
            drv.find_element(*Header.USER_NAME).text ==
            Config.DEFAULT_USERNAME
        )

    @pytest.mark.parametrize('email', (
        'strugov@gmail',
        'strugov.gmail.com',
        '@gmail.com',
        'strugov@.com',
    ))
    def test_registration_invalid_email(self, drv, email, register):
        register(drv, email, Config.TEST_USER_PASS)
        wd_wait(drv, Config.TIMEOUT).until(
            exp_conds.visibility_of_element_located(RegModal.ERROR_MESSAGE)
        )

        assert drv.find_element(*RegModal.ERROR_MESSAGE).is_displayed()
        assert 'inputError' in drv.find_element(
            *RegModal.EMAIL_INPUT,
        ).find_element(*Utils.PARENT).get_attribute('class')
        assert 'inputError' in drv.find_element(
            *RegModal.PASSWORD_INPUT,
        ).find_element(*Utils.PARENT).get_attribute('class')
        assert 'inputError' in drv.find_element(
            *RegModal.SUBMIT_PASSWORD_INPUT,
        ).find_element(*Utils.PARENT).get_attribute('class')

    def test_registration_existing_user(self, drv, register):
        register(drv, Config.TEST_USER_EMAIL, Config.TEST_USER_PASS)
        wd_wait(drv, Config.TIMEOUT).until(
            exp_conds.visibility_of_element_located(RegModal.ERROR_MESSAGE)
        )

        assert drv.find_element(*RegModal.ERROR_MESSAGE).is_displayed()
        assert 'inputError' in drv.find_element(
            *RegModal.EMAIL_INPUT,
        ).find_element(*Utils.PARENT).get_attribute('class')
        assert 'inputError' in drv.find_element(
            *RegModal.PASSWORD_INPUT,
        ).find_element(*Utils.PARENT).get_attribute('class')
        assert 'inputError' in drv.find_element(
            *RegModal.SUBMIT_PASSWORD_INPUT,
        ).find_element(*Utils.PARENT).get_attribute('class')
