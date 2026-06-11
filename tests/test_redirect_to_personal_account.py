
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators import Login_Locators, Personal_account_locators, Main_page_locators
from url import LOGIN_URL


class TestPersonalAccount:
        
    def test_personal_account_button_redirects_to_profile(self, random_user):

        email, password, driver = random_user
        driver.get(LOGIN_URL)

        driver.find_element(*Login_Locators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*Login_Locators.PASSWORD_FIELD).send_keys(password)
        driver.find_element(*Login_Locators.ENTER_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Main_page_locators.ORDER_BUTTON))
        
        driver.find_element(*Main_page_locators.PERSONAL_ACCOUNT_BUTTON).click()

        profile_button_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(Personal_account_locators.PROFILE_BUTTON))
        
        assert profile_button_element.is_displayed(), "Переход в личный кабинет не выполнен"
        