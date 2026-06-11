


from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators import Login_Locators, Main_page_locators, Registration_locators, Forgot_password_locators
from data import Credentials
from url import MAIN_URL, REGISTRATION_URL, FORGOT_PASSWORD_URL


class TestLogin:
    def test_login_via_login_button_on_main_page(self, driver):

        driver.get(MAIN_URL)
        email, password = Credentials.email, Credentials.password
        driver.find_element(*Main_page_locators.LOG_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Login_Locators.HEADER_ENTER))

        driver.find_element(*Login_Locators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*Login_Locators.PASSWORD_FIELD).send_keys(password)
        driver.find_element(*Login_Locators.ENTER_BUTTON).click()

        
        order_button_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Main_page_locators.ORDER_BUTTON))

        assert order_button_element.text == 'Оформить заказ'



    def test_login_personal_account_button(self, driver):

        driver.get(MAIN_URL)
        email, password = Credentials.email, Credentials.password
        driver.find_element(*Main_page_locators.PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Login_Locators.HEADER_ENTER))

        driver.find_element(*Login_Locators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*Login_Locators.PASSWORD_FIELD).send_keys(password)
        driver.find_element(*Login_Locators.ENTER_BUTTON).click()

        order_button_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Main_page_locators.ORDER_BUTTON))

        assert order_button_element.text == 'Оформить заказ'


    def test_login_from_registration_form(self, driver):

        driver.get(REGISTRATION_URL)
        email, password = Credentials.email, Credentials.password
        driver.find_element(*Registration_locators.ENTER_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Login_Locators.HEADER_ENTER))

        driver.find_element(*Login_Locators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*Login_Locators.PASSWORD_FIELD).send_keys(password)
        driver.find_element(*Login_Locators.ENTER_BUTTON).click()

        order_button_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Main_page_locators.ORDER_BUTTON))

        assert order_button_element.text == 'Оформить заказ'




    def test_login_from_forgot_password_form(self, driver):

        driver.get(FORGOT_PASSWORD_URL)
        email, password = Credentials.email, Credentials.password
        driver.find_element(*Forgot_password_locators.ENTER_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Login_Locators.HEADER_ENTER))
        
        driver.find_element(*Login_Locators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*Login_Locators.PASSWORD_FIELD).send_keys(password)
        driver.find_element(*Login_Locators.ENTER_BUTTON).click()

        order_button_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Main_page_locators.ORDER_BUTTON))

        assert order_button_element.text == 'Оформить заказ'