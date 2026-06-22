import logging
from pathlib import Path

# Preparamos la carpeta donde vamos a guardar los registros del sistema
LOG_DIR = Path("logs")

if not LOG_DIR.exists():
    LOG_DIR.mkdir()

# Configuramos como se van a ver los mensajes en el archivo
logging.basicConfig(
    filename=LOG_DIR / 'system.log',
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)

def registrar(mensaje: str, tipo: str = "INFO") -> None:
    # Esta funcion es un atajo para escribir en el log segun la gravedad del asunto
    tipo = tipo.upper()
    if tipo == "ERROR":
        logging.error(mensaje)
    elif tipo == "WARNING":
        logging.warning(mensaje)
    else:
        logging.info(mensaje)