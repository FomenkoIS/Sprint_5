from selenium.webdriver.common.by import By

class Login_Locators:

    HEADER_ENTER = (By.XPATH, ".//h2[text()='Вход']")
    EMAIL_FIELD = (By.XPATH, './/div[label[text()="Email"]]/input')
    PASSWORD_FIELD = (By.XPATH, './/input[@name="Пароль"]')
    ENTER_BUTTON = (By.XPATH, ".//button[text()='Войти']")

class Registration_locators:
    NAME_FIELD = (By.XPATH, './/div[label[text()="Имя"]]/input')
    EMAIL_FIELD = (By.XPATH, './/div[label[text()="Email"]]/input')
    PASSWORD_FIELD = (By.XPATH, './/input[@name="Пароль"]')
    REGISTRATION_BUTTON = (By.XPATH, ".//form/button")
    INVALID_PASSWORD_ERROR_TEXT = (By.XPATH, ".//p[@class='input__error text_type_main-default']")
    ENTER_BUTTON = (By.XPATH, './/a[@href="/login"]')


class Personal_account_locators:
    
    PROFILE_BUTTON = (By.XPATH, './/a[@href="/account/profile"]')
    EXIT_BUTTON = (By.XPATH, './/nav/ul/li/button')

class Main_page_locators:
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, './/a[@href="/account"]')
    MAIN_PAGE_HEADER = (By.XPATH, './/h1')
    LOGO = (By.XPATH, './/div/a[@href="/"]')
    ORDER_BUTTON = (By.XPATH, ".//div[@class='BurgerConstructor_basket__container__2fUl3 mt-10']/button[text()='Оформить заказ']")
    CONSTRUCTOR_BUTTON = (By.XPATH, './/a[@href="/"]//p[text()="Конструктор"]')
    LOG_ACCOUNT_BUTTON = (By.XPATH, ".//button[text()='Войти в аккаунт']")
    BUNS_BUTTON = (By.XPATH, ".//span[text()='Булки']/..")
    SAUCES_BUTTON = (By.XPATH, ".//span[text()='Соусы']/..")
    FILLING_BUTTON = (By.XPATH, ".//span[text()='Начинки']/..")

class Forgot_password_locators():
    ENTER_BUTTON = (By.XPATH, '//a[@href="/login"]')