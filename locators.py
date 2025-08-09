from selenium.webdriver.common.by import By


class Utils:
    PARENT = (By.XPATH, '..')


class Header:
    LOGIN_AND_REG_BTN = (By.XPATH, './/button[text()="Вход и регистрация"]')
    CREATE_LISTING_BTN = (
        By.XPATH,
        './/button[text()="Разместить объявление"]',
    )
    AVATAR = (By.XPATH, './/button[@class="circleSmall"]/*[name()="svg"]')
    USER_NAME = (By.CLASS_NAME, 'profileText')
    LOGOUT_BTN = (By.XPATH, './/button[text()="Выйти"]')


class LoginModal:
    DEFAULT_TITLE = (By.XPATH, './/form/div/h1[text()="Войти"]')
    CREATE_NOT_LOGGED_TITLE = (
        By.XPATH,
        './/form/div/h1[text()="Чтобы разместить объявление, авторизуйтесь"]',
    )
    EMAIL_INPUT = (By.NAME, 'email')
    PASSWORD_INPUT = (By.NAME, 'password')
    LOGIN_BTN = (By.XPATH, './/button[text()="Войти"]')
    NO_ACC_BTN = (By.XPATH, './/button[text()="Нет аккаунта"]')


class RegModal:
    TITLE = (By.XPATH, './/form/div/h1[text()="Зарегистрироваться"]')
    EMAIL_INPUT = (By.NAME, 'email')
    PASSWORD_INPUT = (By.NAME, 'password')
    SUBMIT_PASSWORD_INPUT = (By.NAME, 'submitPassword')
    CREATE_ACC_BTN = (By.XPATH, './/button[text()="Создать аккаунт"]')
    ERROR_MESSAGE = (By.XPATH, './/span[text()="Ошибка"]')


class CreateListing:
    TITLE = (By.XPATH, './/h1[text()="Новое объявление"]')
    NAME_INPUT = (By.NAME, 'name')
    DESCRIPTION_TEXTAREA = (By.XPATH, './/textarea[@name="description"]')
    PRICE_INPUT = (By.NAME, 'price')
    PUBLISH_BTN = (By.XPATH, './/button[text()="Опубликовать"]')
    CONDITION_NEW_RBTN = (
        By.XPATH,
        './/input[@value="Новый"]/following-sibling::div[1]'
    )
    CONDITION_USED_RBTN = (
        By.XPATH,
        './/input[@value="Б/У"]/following-sibling::div[1]'
    )
    CITY_INPUT = (By.NAME, 'city')
    CATEGORY_DROPDOWN = (
        By.XPATH,
        './/input[@name="category"]/following-sibling::button[1]'
    )
    CATEGORY_ELEMENTS = (
        By.XPATH,
        './/input[@name="category"]/../following-sibling::div[1]/button'
    )
    CITY_DROPDOWN = (
        By.XPATH,
        './/input[@name="city"]/following-sibling::button[1]'
    )
    CITY_ELEMENTS = (
        By.XPATH,
        './/input[@name="city"]/../following-sibling::div[1]/button'
    )


class Profile:
    MY_LISTINGS_TITLE = (By.XPATH, './/h1[text()="Мои объявления"]')
    MY_LISTINGS_CARDS = (
        By.XPATH,
        (
            './/h1[text()="Мои объявления"]'
            '/following-sibling::div[1]//div[@class="card"]'
        ),
    )
    MY_LISTINGS_CARD_NAME = (By.XPATH, './/div[@class="about"]/h2')
    MY_LISTINGS_NEXT_BTN = (
        By.XPATH,
        (
            './/h1[text()="Мои объявления"]/following-sibling::div[1]'
            '//button[contains(@class, "arrowButton--right")]'
        ),
    )


class CardList:
    FILTER_APPLY_BTN = (By.XPATH, './/form//button[text()="Применить"]')
