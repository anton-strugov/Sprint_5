from uuid import uuid4
from random import randint
from typing import Callable

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as exp_conds
from selenium.webdriver.support.wait import WebDriverWait as wd_wait

from locators import (
    Header,
    LoginModal,
    CreateListing,
    Utils,
    Profile,
    CardList,
)
from config import Config


class TestCreateListing:
    def test_create_listing_not_logged(self, drv: WebDriver):
        drv.get(Config.BASE_URL)
        drv.find_element(*Header.CREATE_LISTING_BTN).click()
        wd_wait(drv, Config.TIMEOUT).until(
            exp_conds.visibility_of_element_located(
                LoginModal.CREATE_NOT_LOGGED_TITLE,
            )
        )

        assert drv.find_element(
            *LoginModal.CREATE_NOT_LOGGED_TITLE,
        ).is_displayed()

    def test_create_listing_logged_new_user(
        self,
        drv,
        register: Callable,
        unique_email,
    ):
        register(drv, unique_email, Config.TEST_USER_PASS)
        wd_wait(drv, Config.TIMEOUT).until(
            exp_conds.visibility_of_element_located(Header.LOGOUT_BTN)
        )

        drv.find_element(*Header.CREATE_LISTING_BTN).click()
        wd_wait(drv, Config.TIMEOUT).until(
            exp_conds.visibility_of_element_located(CreateListing.TITLE),
        )
        name = f'Название товара {uuid4()}'
        drv.find_element(*CreateListing.NAME_INPUT).send_keys(name)
        drv.find_element(*CreateListing.CATEGORY_DROPDOWN).click()
        wd_wait(drv, Config.TIMEOUT).until(
            exp_conds.visibility_of_element_located(
                CreateListing.CATEGORY_ELEMENTS,
            )
        )
        category_elements = drv.find_elements(*CreateListing.CATEGORY_ELEMENTS)
        category_elements[randint(0, len(category_elements) - 1)].click()
        (
            drv.find_element(*CreateListing.CONDITION_NEW_RBTN),
            drv.find_element(*CreateListing.CONDITION_USED_RBTN),
        )[randint(0, 1)].click()
        drv.find_element(*CreateListing.CITY_DROPDOWN).click()
        wd_wait(drv, Config.TIMEOUT).until(
            exp_conds.visibility_of_element_located(
                CreateListing.CITY_ELEMENTS,
            )
        )
        city_elements = drv.find_elements(*CreateListing.CITY_ELEMENTS)
        city_elements[randint(0, len(city_elements) - 1)].click()
        drv.find_element(*CreateListing.DESCRIPTION_TEXTAREA).send_keys(
            f'Описание товара "{name}"',
        )
        drv.find_element(*CreateListing.PRICE_INPUT).send_keys(
            randint(1, 1000000),
        )
        drv.find_element(*CreateListing.PUBLISH_BTN).click()
        wd_wait(drv, Config.TIMEOUT).until(
            exp_conds.element_to_be_clickable(
                CardList.FILTER_APPLY_BTN,
            )
        )
        drv.find_element(*Header.AVATAR).find_element(*Utils.PARENT).click()
        wd_wait(drv, Config.TIMEOUT).until(
            exp_conds.visibility_of_all_elements_located(
                Profile.MY_LISTINGS_CARDS,
            )
        )
        cards = drv.find_elements(*Profile.MY_LISTINGS_CARDS)

        assert len(cards) == 1
        assert (
            cards[0].find_element(*Profile.MY_LISTINGS_CARD_NAME).text ==
            name
        )
