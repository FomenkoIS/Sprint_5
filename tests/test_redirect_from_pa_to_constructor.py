
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators import Login_Locators, Personal_account_locators, Main_page_locators
from url import MAIN_URL, LOGIN_URL



class TestRedirectFromPersonalAccount:
        
    def test_redirect_from_pa_to_constructor(self, random_user):

        email, password, driver = random_user
        driver.get(LOGIN_URL)

        driver.find_element(*Login_Locators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*Login_Locators.PASSWORD_FIELD).send_keys(password)
        driver.find_element(*Login_Locators.ENTER_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Main_page_locators.ORDER_BUTTON))
        
        driver.find_element(*Main_page_locators.PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Personal_account_locators.PROFILE_BUTTON))
        
        driver.find_element(*Main_page_locators.CONSTRUCTOR_BUTTON).click()

        main_page_header_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Main_page_locators.MAIN_PAGE_HEADER))
        
        assert main_page_header_element.text == 'Соберите бургер', 'Переход на страницу конструктора не произошел'



    def test_redirect_from_pa_to_constructor_from_logo(self, random_user):

        email, password, driver = random_user
        driver.get(LOGIN_URL)

        driver.find_element(*Login_Locators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*Login_Locators.PASSWORD_FIELD).send_keys(password)
        driver.find_element(*Login_Locators.ENTER_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Main_page_locators.ORDER_BUTTON))
        
        driver.find_element(*Main_page_locators.PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Personal_account_locators.PROFILE_BUTTON))
        
        driver.find_element(*Main_page_locators.LOGO).click()

        main_page_header_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Main_page_locators.MAIN_PAGE_HEADER))
        
        assert main_page_header_element.text == 'Соберите бургер', 'Переход на страницу конструктора не произошел'