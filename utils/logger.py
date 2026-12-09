import logging
import pathlib

carpeta_logs = pathlib.Path("logs")
carpeta_logs.mkdir(exist_ok=True)

logger = logging.getLogger("saucedemo")
logger.setLevel(logging.INFO)

if not logger.handlers:
    archivo = logging.FileHandler(carpeta_logs / "suite.log", encoding="utf-8")
    archivo.setFormatter(
        logging.Formatter("%(asctime)s %(levelname)s - %(message)s", "%Y-%m-%d %H:%M:%S")
    )
    logger.addHandler(archivo)
