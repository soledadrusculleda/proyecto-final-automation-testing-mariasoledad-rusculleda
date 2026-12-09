from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.logger import logger


class CheckoutPage:
    CAMPO_NOMBRE = (By.ID, "first-name")
    CAMPO_APELLIDO = (By.ID, "last-name")
    CAMPO_CODIGO_POSTAL = (By.ID, "postal-code")
    BOTON_CONTINUAR = (By.ID, "continue")
    BOTON_FINALIZAR = (By.ID, "finish")
    SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    MENSAJE_FINAL = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def completar_datos(self, nombre, apellido, codigo_postal):
        logger.info("Completando datos del comprador")
        self.wait.until(EC.visibility_of_element_located(self.CAMPO_NOMBRE)).send_keys(nombre)
        self.driver.find_element(*self.CAMPO_APELLIDO).send_keys(apellido)
        self.driver.find_element(*self.CAMPO_CODIGO_POSTAL).send_keys(codigo_postal)
        self.driver.find_element(*self.BOTON_CONTINUAR).click()

    def obtener_subtotal(self):
        # el texto es "Item total: $39.98"
        texto = self.wait.until(EC.visibility_of_element_located(self.SUBTOTAL)).text
        return float(texto.split("$")[1])

    def finalizar_compra(self):
        logger.info("Finalizando la compra")
        self.driver.find_element(*self.BOTON_FINALIZAR).click()

    def obtener_mensaje_final(self):
        return self.wait.until(EC.visibility_of_element_located(self.MENSAJE_FINAL)).text

    def obtener_error(self):
        return self.wait.until(EC.visibility_of_element_located(self.MENSAJE_ERROR)).text
