import time

import data
import helpers
from pages import UrbanRoutesPage
from selenium import webdriver

class TestUrbanRoutes:
    @classmethod
    def setup_class(cls):
        # do not modify - we need additional logging enabled in order to retrieve phone confirmation code
        from selenium.webdriver import DesiredCapabilities
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome()
        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            print("Connected to the Urban Routes server")
        else:
            print("Cannot connect to Urban Routes. Check the server is on and still running")

    def test_set_route(self):
        page = UrbanRoutesPage(self.driver)
        self.driver.get(data.URBAN_ROUTES_URL)
        page.input_from_address(data.ADDRESS_FROM)
        page.input_to_address(data.ADDRESS_TO)
        assert data.ADDRESS_FROM == page.get_from()
        assert data.ADDRESS_TO == page.get_to()


    def test_select_plan(self):
        page = UrbanRoutesPage(self.driver)
        self.driver.get(data.URBAN_ROUTES_URL)
        page.input_from_address(data.ADDRESS_FROM)
        page.input_to_address(data.ADDRESS_TO)
        page.click_call_a_taxi()
        page.select_supportive()
        assert page.supportive_assertion() == 'Supportive'


    def test_fill_phone_number(self):
        page = UrbanRoutesPage(self.driver)
        self.driver.get(data.URBAN_ROUTES_URL)
        page.input_from_address(data.ADDRESS_FROM)
        page.input_to_address(data.ADDRESS_TO)
        page.click_call_a_taxi()
        page.select_supportive()
        page.click_phone_number_button()
        page.input_phone_number(data.PHONE_NUMBER)
        page.click_phone_number_next()
        code = helpers.retrieve_phone_code(self.driver)
        page.fill_in_phone_code(code)
        page.click_phone_number_confirm()
        assert page.get_phone_number() == data.PHONE_NUMBER

    def test_fill_card(self):
        page = UrbanRoutesPage(self.driver)
        self.driver.get(data.URBAN_ROUTES_URL)
        page.input_from_address(data.ADDRESS_FROM)
        page.input_to_address(data.ADDRESS_TO)
        page.click_call_a_taxi()
        page.select_supportive()
        page.click_payment_method()
        page.click_add_card()
        page.input_card_number(data.CARD_NUMBER)
        page.input_card_code(data.CARD_CODE)
        page.click_card_link_button()
        assert page.get_payment_method() == 'Card'


    def test_comment_for_driver(self):
        page = UrbanRoutesPage(self.driver)
        self.driver.get(data.URBAN_ROUTES_URL)
        page.input_from_address(data.ADDRESS_FROM)
        page.input_to_address(data.ADDRESS_TO)
        page.click_call_a_taxi()
        page.input_comment_for_driver(data.MESSAGE_FOR_DRIVER)
        assert page.get_comment_for_driver() == data.MESSAGE_FOR_DRIVER


    def test_order_blanket_and_handkerchiefs(self):
        page = UrbanRoutesPage(self.driver)
        self.driver.get(data.URBAN_ROUTES_URL)
        page.input_from_address(data.ADDRESS_FROM)
        page.input_to_address(data.ADDRESS_TO)
        page.click_call_a_taxi()
        page.select_supportive()
        page.click_blanket_slider()
        assert page.get_blanket_check()

    def test_order_2_ice_creams(self):
        number_of_ice_creams = 2
        page = UrbanRoutesPage(self.driver)
        self.driver.get(data.URBAN_ROUTES_URL)
        page.input_from_address(data.ADDRESS_FROM)
        page.input_to_address(data.ADDRESS_TO)
        page.click_call_a_taxi()
        page.select_supportive()
        page.click_ice_cream_counter()
        actual_value = page.get_ice_cream_counter()
        expected_value = "2"
        assert actual_value == expected_value





    def test_car_search_model_appears(self):
        page = UrbanRoutesPage(self.driver)
        self.driver.get(data.URBAN_ROUTES_URL)
        page.input_from_address(data.ADDRESS_FROM)
        page.input_to_address(data.ADDRESS_TO)
        page.click_call_a_taxi()
        page.select_supportive()
        page.click_phone_number_button()
        page.input_phone_number(data.PHONE_NUMBER)
        page.click_phone_number_next()
        code = helpers.retrieve_phone_code(self.driver)
        page.fill_in_phone_code(code)
        page.click_phone_number_confirm()
        page.input_comment_for_driver(data.MESSAGE_FOR_DRIVER)
        page.click_order_button()
        assert page.verify_car_search_model_is_displayed()



    @classmethod
    def teardown_class(cls):
        cls.driver.quit()