import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.driver import crear_driver
from utils.logger import logger


@pytest.fixture
def driver():
    logger.info("Abriendo el navegador")
    driver = crear_driver()
    yield driver
    logger.info("Cerrando el navegador")
    driver.quit()


@pytest.fixture
def usuario_logueado(driver):
    login = LoginPage(driver)
    login.abrir()
    login.login("standard_user", "secret_sauce")
    return InventoryPage(driver)
