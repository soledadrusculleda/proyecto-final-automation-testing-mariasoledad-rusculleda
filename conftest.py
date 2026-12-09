import base64
import pathlib
import re
from datetime import datetime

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


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # Solo cuando falla el test (no en setup ni teardown)
    if report.when == "call" and report.failed:
        logger.error("FALLÓ el test %s", item.name)

        driver = item.funcargs.get("driver")
        if driver is None:
            return  # los tests de API no tienen navegador

        carpeta = pathlib.Path("reports/screenshots")
        carpeta.mkdir(parents=True, exist_ok=True)

        fecha = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        nombre_test = re.sub(r"[^\w-]", "_", item.name)
        ruta = carpeta / f"{fecha}_{nombre_test}.png"

        driver.save_screenshot(str(ruta))
        logger.info("Captura guardada en %s", ruta)

        # Agrega la captura al reporte HTML
        pytest_html = item.config.pluginmanager.getplugin("html")
        imagen = base64.b64encode(ruta.read_bytes()).decode()
        extras = getattr(report, "extras", [])
        extras.append(pytest_html.extras.png(imagen))
        report.extras = extras
