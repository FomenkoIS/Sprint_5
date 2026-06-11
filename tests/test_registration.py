
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators import Login_Locators, Registration_locators
from generators import generate_random_credentials
from url import REGISTRATION_URL


class TestRegistration:
    def test_registration_success(self, driver):

        driver.get(REGISTRATION_URL)
        email, password = generate_random_credentials()

        driver.find_element(*Registration_locators.NAME_FIELD).send_keys('Яков')
        driver.find_element(*Registration_locators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*Registration_locators.PASSWORD_FIELD).send_keys(password)
        driver.find_element(*Registration_locators.REGISTRATION_BUTTON).click()

        header_login_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Login_Locators.HEADER_ENTER))

        assert header_login_element.text == 'Вход'


    def test_registration_invalid_password(self, driver):
        
        driver.get(REGISTRATION_URL)
        email, _ = generate_random_credentials()

        driver.find_element(*Registration_locators.NAME_FIELD).send_keys('Яков')
        driver.find_element(*Registration_locators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*Registration_locators.PASSWORD_FIELD).send_keys('1234')
        driver.find_element(*Registration_locators.REGISTRATION_BUTTON).click()

        invalid_pass_error_text_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Registration_locators.INVALID_PASSWORD_ERROR_TEXT))
        
        assert invalid_pass_error_text_element.text == 'Некорректный пароль'