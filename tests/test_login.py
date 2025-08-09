from selenium.webdriver.support import expected_conditions as exp_conds
from selenium.webdriver.support.wait import WebDriverWait as wd_wait

from locators import Header
from config import Config


class TestLogin:
    def test_login_acc_exist(self, drv, login):
        login(drv, Config.TEST_USER_EMAIL, Config.TEST_USER_PASS)
        wd_wait(drv, Config.TIMEOUT).until(
            exp_conds.visibility_of_element_located(Header.LOGOUT_BTN)
        )

        assert drv.current_url == Config.BASE_URL
        assert drv.find_element(*Header.AVATAR).is_displayed()
        assert (
            drv.find_element(*Header.USER_NAME).text ==
            Config.DEFAULT_USERNAME
        )
