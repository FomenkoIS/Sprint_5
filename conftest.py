import pytest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from url import REGISTRATION_URL
from locators import Registration_locators, Login_Locators
from generators import generate_random_credentials


@pytest.fixture(scope="function")
def driver():
    options = Options()
    options.add_argument("--window-size=1920,1080")  

    driver = webdriver.Chrome(options=options)

    yield driver

    driver.quit()

@pytest.fixture(scope="function")
def random_user(driver):

    driver.get(REGISTRATION_URL)
    email, password = generate_random_credentials()

    driver.find_element(*Registration_locators.NAME_FIELD).send_keys('Яков')
    driver.find_element(*Registration_locators.EMAIL_FIELD).send_keys(email)
    driver.find_element(*Registration_locators.PASSWORD_FIELD).send_keys(password)
    driver.find_element(*Registration_locators.REGISTRATION_BUTTON).click()

    header_login_element = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(Login_Locators.HEADER_ENTER))

    return email, password, driver