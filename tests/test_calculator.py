import unittest
from pathlib import Path

from selenium import webdriver

from pages.calculator_page import CalculatorPage


class CalculatorTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.page = CalculatorPage(self.driver)
        self.page.open()

    def tearDown(self):
        screenshot_dir = Path("screenshots")
        screenshot_dir.mkdir(exist_ok=True)
        screenshot_path = screenshot_dir / f"{self._testMethodName}.png"
        self.driver.save_screenshot(str(screenshot_path))
        self.driver.quit()

    def test_addition(self):
        self.assertIn("= 5", self.page.calculate(2, 3, "+"))

    def test_subtraction(self):
        self.assertIn("= 2", self.page.calculate(5, 3, "-"))

    def test_multiplication(self):
        self.assertIn("= 12", self.page.calculate(4, 3, "*"))

    def test_division(self):
        self.assertIn("= 4", self.page.calculate(8, 2, "/"))

    def test_division_by_zero(self):
        self.assertIn("= null", self.page.calculate(1, 0, "/"))

    def test_zero_divided_by_zero(self):
        self.assertIn("= null", self.page.calculate(0, 0, "/"))

    def test_negative_numbers(self):
        self.assertIn("= 1", self.page.calculate(-2, 3, "+"))

    def test_increment_buttons(self):
        self.page.click_increment_first()
        self.page.click_increment_second()
        self.assertIn("1 + 1 = 2", self.page.get_result())

    def test_decrement_buttons(self):
        self.page.select_operation("-")
        self.page.click_decrement_first()
        self.page.click_decrement_second()
        self.assertIn("-1 - -1 = 0", self.page.get_result())


if __name__ == "__main__":
    unittest.main()
