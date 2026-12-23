import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Registration(unittest.TestCase):
    def register(self, number):
        with webdriver.Edge() as browser:
            browser.get(f"https://suninjuly.github.io/registration{number}.html")
            for name, value in (("first", "Test"), ("second", "Student"), ("third", "test@example.org")):
                browser.find_element(By.CSS_SELECTOR, f".first_block .{name}").send_keys(value)
            browser.find_element(By.CSS_SELECTOR, "button.btn").click()
            heading = WebDriverWait(browser, 10).until(EC.visibility_of_element_located((By.TAG_NAME, "h1")))
            self.assertEqual(heading.text, "Congratulations! You have successfully registered!")

    def test_first_form(self):
        self.register(1)

    def test_second_form(self):
        self.register(2)


if __name__ == "__main__":
    unittest.main()
