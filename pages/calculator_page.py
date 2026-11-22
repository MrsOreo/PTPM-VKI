from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

URL = "https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/"


class CalculatorPage:
    _FIRST_NUMBER = (By.XPATH, "//input[@ng-model='a']")
    _SECOND_NUMBER = (By.XPATH, "//input[@ng-model='b']")
    _OPERATION = (By.XPATH, "//select[@ng-model='operation']")
    _RESULT = (By.CSS_SELECTOR, "b.result")
    _INCREMENT_FIRST = (By.XPATH, "//button[@ng-click='inca()']")
    _DECREMENT_FIRST = (By.XPATH, "//button[@ng-click='deca()']")
    _INCREMENT_SECOND = (By.XPATH, "//button[@ng-click='incb()']")
    _DECREMENT_SECOND = (By.XPATH, "//button[@ng-click='decb()']")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(URL)

    def enter_first_number(self, number):
        field = self.driver.find_element(*self._FIRST_NUMBER)
        field.clear()
        field.send_keys(str(number))

    def enter_second_number(self, number):
        field = self.driver.find_element(*self._SECOND_NUMBER)
        field.clear()
        field.send_keys(str(number))

    def select_operation(self, operation):
        select = Select(self.driver.find_element(*self._OPERATION))
        select.select_by_value(operation)

    def click_increment_first(self):
        self.driver.find_element(*self._INCREMENT_FIRST).click()

    def click_decrement_first(self):
        self.driver.find_element(*self._DECREMENT_FIRST).click()

    def click_increment_second(self):
        self.driver.find_element(*self._INCREMENT_SECOND).click()

    def click_decrement_second(self):
        self.driver.find_element(*self._DECREMENT_SECOND).click()

    def get_result(self):
        return self.driver.find_element(*self._RESULT).text

    def calculate(self, first, second, operation):
        self.enter_first_number(first)
        self.enter_second_number(second)
        self.select_operation(operation)
        return self.get_result()
