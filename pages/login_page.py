import logging

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    INVENTORY_CONTAINER = (By.ID, "inventory_container")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)
        form_ready = EC.visibility_of_element_located(self.USERNAME)
        try:
            self.wait.until(form_ready)
        except TimeoutException:
            if self.driver.current_url != "data:,":
                raise
            logging.getLogger(__name__).warning("Chrome sigue en data:, se repite la navegación inicial")
            self.driver.get(url)
            self.wait.until(form_ready)
        return self

    def submit(self, username, password):
        self.wait.until(EC.visibility_of_element_located(self.USERNAME)).send_keys(username)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()
        return self

    def error_message(self):
        return self.wait.until(EC.visibility_of_element_located(self.ERROR)).text

    def login(self, username, password):
        self.submit(username, password)
        self.wait.until(EC.visibility_of_element_located(self.INVENTORY_CONTAINER))
        return self
