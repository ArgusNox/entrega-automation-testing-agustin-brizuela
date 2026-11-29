import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

logger = logging.getLogger(__name__)

class CheckoutPage:
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    ITEMS = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    FINISH = (By.ID, "finish")
    CONFIRMATION = (By.CSS_SELECTOR, "[data-test='complete-header']")

    def __init__(self, driver, timeout=10):
        self.wait = WebDriverWait(driver, timeout)

    def enter_customer(self, first_name, last_name, postal_code):
        logger.info("Completando los datos de envío")
        for locator, value in ((self.FIRST_NAME, first_name), (self.LAST_NAME, last_name),
                               (self.POSTAL_CODE, postal_code)):
            field = self.wait.until(EC.visibility_of_element_located(locator), f"Campo ausente: {locator[1]}")
            field.send_keys(value)
        logger.info("Continuando al resumen del pedido")
        self.wait.until(EC.element_to_be_clickable(self.CONTINUE)).click()

    def summary_products(self):
        self.wait.until(EC.visibility_of_element_located(self.FINISH))
        return [item.text for item in self.wait.until(EC.visibility_of_all_elements_located(self.ITEMS))]

    def finish(self):
        logger.info("Confirmando el pedido")
        self.wait.until(EC.element_to_be_clickable(self.FINISH)).click()
        return self.wait.until(EC.visibility_of_element_located(self.CONFIRMATION)).text
