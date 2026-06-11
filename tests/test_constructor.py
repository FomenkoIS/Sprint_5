
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from url import MAIN_URL
from locators import Main_page_locators


class TestConstructor:

    def test_constructor_buns_button(self, driver):

        driver.get(MAIN_URL)
        driver.find_element(*Main_page_locators.SAUCES_BUTTON).click()

        WebDriverWait(driver, 3).until(
            EC.text_to_be_present_in_element_attribute(Main_page_locators.SAUCES_BUTTON, 'class', 'current'))
        
        WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(Main_page_locators.BUNS_BUTTON))

        driver.find_element(*Main_page_locators.BUNS_BUTTON).click()

        WebDriverWait(driver, 3).until(
            EC.text_to_be_present_in_element_attribute(Main_page_locators.BUNS_BUTTON, 'class', 'current'))
        
        buns_button = driver.find_element(*Main_page_locators.BUNS_BUTTON)
        assert 'current' in buns_button.get_attribute('class'), 'Кнопка Булки не активна'

    def test_constructor_sauces_button(self, driver):

        driver.get(MAIN_URL)
    
        driver.find_element(*Main_page_locators.SAUCES_BUTTON).click()
        WebDriverWait(driver, 3).until(
            EC.text_to_be_present_in_element_attribute(Main_page_locators.SAUCES_BUTTON, 'class', 'current'))
        
        sauces_button = driver.find_element(*Main_page_locators.SAUCES_BUTTON)
        assert 'current' in sauces_button.get_attribute('class'), 'Кнопка Соусы не активна'

    def test_constructor_fillings_button(self, driver):

        driver.get(MAIN_URL)
    
        driver.find_element(*Main_page_locators.FILLING_BUTTON).click()
        WebDriverWait(driver, 3).until(
            EC.text_to_be_present_in_element_attribute(Main_page_locators.FILLING_BUTTON, 'class', 'current'))
    
        fillings_button = driver.find_element(*Main_page_locators.FILLING_BUTTON)
        assert 'current' in fillings_button.get_attribute('class'), 'Кнопка Начинки не активна'

