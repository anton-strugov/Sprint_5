from selenium.webdriver.support import expected_conditions as exp_conds
from selenium.webdriver.support.wait import WebDriverWait as wd_wait

from locators import Header
from config import Config


class TestLogout:
    def test_logout(self, drv, login):
        login(drv, Config.TEST_USER_EMAIL, Config.TEST_USER_PASS)
        wd_wait(drv, Config.TIMEOUT).until(
            exp_conds.visibility_of_element_located(Header.LOGOUT_BTN)
        )

        drv.find_element(*Header.LOGOUT_BTN).click()
        wd_wait(drv, Config.TIMEOUT).until_not(
            exp_conds.presence_of_element_located(Header.USER_NAME)
        )

        assert len(drv.find_elements(*Header.AVATAR)) == 0
        assert len(drv.find_elements(*Header.USER_NAME)) == 0
        assert drv.find_element(*Header.LOGIN_AND_REG_BTN).is_displayed()
