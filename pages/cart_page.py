from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.logger import logger


class CartPage:
    NOMBRE = (By.CLASS_NAME, "inventory_item_name")
    PRECIO = (By.CLASS_NAME, "inventory_item_price")
    BOTON_CHECKOUT = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_productos(self):
        self.wait.until(EC.visibility_of_element_located(self.BOTON_CHECKOUT))
        return [nombre.text for nombre in self.driver.find_elements(*self.NOMBRE)]

    def obtener_precios(self):
        precios = self.driver.find_elements(*self.PRECIO)
        return [float(precio.text.replace("$", "")) for precio in precios]

    def ir_al_checkout(self):
        logger.info("Yendo al checkout")
        self.wait.until(EC.element_to_be_clickable(self.BOTON_CHECKOUT)).click()
        self.wait.until(EC.url_contains("/checkout-step-one.html"))
