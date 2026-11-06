from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import time
from selenium.webdriver import Keys

class UrbanRoutesPage:
    FROM_FIELD = (By.ID, 'from')
    TO_FIELD = (By.ID, 'to')
    CALL_A_TAXI = (By.XPATH, "//button[contains(@class, 'button round') and contains(text(), 'Call a taxi')]")
    SUPPORTIVE_ACTIVE = (By.XPATH,
                         "//div[contains(@class, 'tcard-title') and contains(text(), 'Supportive')]/ancestor::div[contains(@class, 'tcard') and contains(@class, 'active')]")

    SUPPORTIVE_CLICK = (By.XPATH,
                        "//div[contains(@class, 'tcard-title') and contains(text(), 'Supportive')]/ancestor::div[contains(@class, 'tcard')]")

    SUPPORTIVE_ASSERTION = (By.XPATH,
                            "//div[contains(@class, 'tcard') and contains(@class, 'active')]//div[contains(@class, 'tcard-title')]")

    PHONE_NUMBER_BUTTON = (By.CLASS_NAME, "np-button")

    PHONE_NUMBER_FIELD = (By.ID, "phone")

    PHONE_NUMBER_NEXT_BUTTON = (By.XPATH, '//button[text() ="Next"]')

    CODE_FIELD = (By.ID, 'code')

    PHONE_NUMBER_CONFIRM_BUTTON = (By.XPATH, '//button[text()="Confirm"]')

    PHONE_NUMBER = (By.CLASS_NAME, "np-text")

    PAYMENT_METHOD = (By.CLASS_NAME, "pp-text")

    ADD_CARD = (By.XPATH, "//div[@class='pp-title' and text()='Add card']")

    INPUT_CARD_NUMBER = (By.ID, "number")

    INPUT_CARD_CODE = (By.XPATH, '//input[@id="code" and @class="card-input"]')

    CARD_LINK_BUTTON = (By.XPATH, "//button[@class='button full' and text()='Link']")

    GET_PAYMENT_METHOD = (By.CLASS_NAME, "pp-value-text")

    COMMENT_FOR_DRIVER = (By. ID, "comment")

    BLANKET_SLIDER = (By.CLASS_NAME, "switch")

    BLANKET_CHECK = (By.CLASS_NAME, "switch-input")

    ICE_CREAM_PLUS_BUTTON = (By.XPATH, "// div[contains( @class ,'r-counter-container')][.// div[normalize-space()='Ice cream']] // div[contains( @ class, 'counter-plus')]")

    ICE_CREAM_COUNTER = (By.CSS_SELECTOR, ".counter-value")

    ORDER_BUTTON = (By.CLASS_NAME, "smart-button")

    CAR_SEARCH_MODEL = (By.CLASS_NAME, "order-body")

    def __init__(self, driver):
        self.driver = driver

    def input_from_address (self, address):
        self.driver.find_element(*self.FROM_FIELD).send_keys(address)

    def input_to_address (self, address):
        self.driver.find_element(*self.TO_FIELD).send_keys(address)

    def get_from (self):
        return self.driver.find_element(*self.FROM_FIELD).get_attribute('value')

    def get_to (self):
        return self.driver.find_element(*self.TO_FIELD).get_attribute('value')

    def click_call_a_taxi(self):
        self.driver.find_element(*self.CALL_A_TAXI).click()

    def select_supportive(self):
        if not self.driver.find_elements(*self.SUPPORTIVE_ACTIVE):
            WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(self.SUPPORTIVE_CLICK)).click()

    def supportive_assertion(self):
        return self.driver.find_element(*self.SUPPORTIVE_ASSERTION).get_attribute('innerHTML')

    def click_phone_number_button(self):
        self.driver.find_element(*self.PHONE_NUMBER_BUTTON).click()

    def input_phone_number(self, number):
        self.driver.find_element(*self.PHONE_NUMBER_FIELD).send_keys(number)

    def click_phone_number_next(self):
        self.driver.find_element(*self.PHONE_NUMBER_NEXT_BUTTON).click()

    def fill_in_phone_code(self, code):
        self.driver.find_element(*self.CODE_FIELD).send_keys(code)

    def click_phone_number_confirm(self):
        self.driver.find_element(*self.PHONE_NUMBER_CONFIRM_BUTTON).click()

    def get_phone_number(self):
       return self.driver.find_element(*self.PHONE_NUMBER).text

    def click_payment_method(self):
        self.driver.find_element(*self.PAYMENT_METHOD).click()

    def click_add_card(self):
        self.driver.find_element(*self.ADD_CARD).click()

    def input_card_number(self, number):
        self.driver.find_element(*self.INPUT_CARD_NUMBER).send_keys(number)

    def input_card_code(self, code):
        self.driver.find_element(*self.INPUT_CARD_CODE).send_keys(code)
        self.driver.find_element(*self.INPUT_CARD_CODE).send_keys(Keys.TAB)

    def click_card_link_button(self):
        self.driver.find_element(*self.CARD_LINK_BUTTON).click()

    def get_payment_method(self):
        return self.driver.find_element(*self.GET_PAYMENT_METHOD).text

    def input_comment_for_driver(self, comment):
        self.driver.find_element(*self.COMMENT_FOR_DRIVER).send_keys(comment)

    def get_comment_for_driver(self):
        return self.driver.find_element(*self.COMMENT_FOR_DRIVER).get_attribute('value')

    def click_blanket_slider(self):
        self.driver.find_element(*self.BLANKET_SLIDER).click()

    def get_blanket_check(self):
        return self.driver.find_element(*self.BLANKET_CHECK).get_property("checked")

    def click_ice_cream_counter(self):
        number_of_ice_creams = 2
        for i in range(number_of_ice_creams):
            WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(self.ICE_CREAM_PLUS_BUTTON)).click()

    def get_ice_cream_counter(self):
        return self.driver.find_element(*self.ICE_CREAM_COUNTER).text

    def click_order_button(self):
        self.driver.find_element(*self.ORDER_BUTTON).click()

    def verify_car_search_model_is_displayed(self):
        return self.driver.find_element(*self.CAR_SEARCH_MODEL).is_displayed()
