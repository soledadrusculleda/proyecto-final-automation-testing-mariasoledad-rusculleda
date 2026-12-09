from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from utils.logger import logger


class InventoryPage:
    TITULO = (By.CSS_SELECTOR, "[data-test='title']")
    PRODUCTOS = (By.CLASS_NAME, "inventory_item")
    NOMBRE = (By.CLASS_NAME, "inventory_item_name")
    PRECIO = (By.CLASS_NAME, "inventory_item_price")
    BOTON_PRODUCTO = (By.TAG_NAME, "button")
    FILTRO = (By.CLASS_NAME, "product_sort_container")
    CONTADOR_CARRITO = (By.CLASS_NAME, "shopping_cart_badge")
    ICONO_CARRITO = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_titulo(self):
        self.wait.until(EC.url_contains("/inventory.html"))
        return self.wait.until(EC.visibility_of_element_located(self.TITULO)).text

    def obtener_nombres(self):
        return [nombre.text for nombre in self.driver.find_elements(*self.NOMBRE)]

    def obtener_precios(self):
        precios = self.driver.find_elements(*self.PRECIO)
        return [float(precio.text.replace("$", "")) for precio in precios]

    def buscar_producto(self, nombre):
        for producto in self.driver.find_elements(*self.PRODUCTOS):
            if producto.find_element(*self.NOMBRE).text == nombre:
                return producto
        raise Exception(f"No se encontró el producto {nombre}")

    def obtener_precio(self, nombre):
        precio = self.buscar_producto(nombre).find_element(*self.PRECIO).text
        return float(precio.replace("$", ""))

    def agregar_al_carrito(self, nombre):
        logger.info("Agregando al carrito: %s", nombre)
        self.buscar_producto(nombre).find_element(*self.BOTON_PRODUCTO).click()

    def ordenar_por(self, opcion):
        # opciones: "az", "za", "lohi" (precio menor a mayor), "hilo" (mayor a menor)
        logger.info("Ordenando productos por '%s'", opcion)
        Select(self.driver.find_element(*self.FILTRO)).select_by_value(opcion)

    def obtener_contador_carrito(self):
        contador = self.driver.find_elements(*self.CONTADOR_CARRITO)
        if contador:
            return int(contador[0].text)
        return 0

    def ir_al_carrito(self):
        logger.info("Yendo al carrito")
        self.wait.until(EC.element_to_be_clickable(self.ICONO_CARRITO)).click()
        self.wait.until(EC.url_contains("/cart.html"))
