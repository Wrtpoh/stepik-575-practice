"""Урок 2.2. Выбор суммы в выпадающем списке."""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


def select_sum():
    with webdriver.Edge() as browser:
        browser.get("https://suninjuly.github.io/selects1.html")
        total = sum(int(browser.find_element(By.ID, field).text) for field in ("num1", "num2"))
        Select(browser.find_element(By.ID, "dropdown")).select_by_value(str(total))
        browser.find_element(By.CSS_SELECTOR, "button[type=submit]").click()
        result = WebDriverWait(browser, 10).until(EC.alert_is_present())
        print(result.text)
        result.accept()


if __name__ == "__main__":
    select_sum()
