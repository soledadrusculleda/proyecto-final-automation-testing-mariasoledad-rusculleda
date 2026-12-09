from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.logger import logger


class LoginPage:
    URL = "https://www.saucedemo.com/"

    CAMPO_USUARIO = (By.ID, "user-name")
    CAMPO_CLAVE = (By.ID, "password")
    BOTON_LOGIN = (By.ID, "login-button")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def abrir(self):
        logger.info("Abriendo %s", self.URL)
        self.driver.get(self.URL)

    def login(self, usuario, clave):
        logger.info("Login con el usuario '%s'", usuario)
        self.wait.until(EC.visibility_of_element_located(self.CAMPO_USUARIO)).send_keys(usuario)
        self.driver.find_element(*self.CAMPO_CLAVE).send_keys(clave)
        self.driver.find_element(*self.BOTON_LOGIN).click()

    def obtener_error(self):
        error = self.wait.until(EC.visibility_of_element_located(self.MENSAJE_ERROR))
        return error.text
