import json
import logging
from pathlib import Path
from typing import Dict, Any, List

# Aqui guardamos la configuracion para no tener que leer el archivo a cada rato
CONF: Dict[str, Any] = {}
CONFIG_FILE = Path("config.json")

def cargar_configuracion() -> None:
    # Esta funcion lee el archivo JSON y lo mete en nuestra variable global
    global CONF
    try:
        with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
            CONF = json.load(f)
    except FileNotFoundError:
        # Si no encontramos el archivo, avisamos y ponemos valores por defecto
        logging.error(f"No encontre el archivo {CONFIG_FILE}. Usare valores por defecto.")
        CONF = {"hosts": [], "timeout": 1.0}
    except json.JSONDecodeError as e:
        # Si el archivo esta mal escrito, tambien ponemos valores por defecto
        logging.error(f"El JSON esta mal formateado: {e}. Usare valores por defecto.")
        CONF = {"hosts": [], "timeout": 1.0}

def obtener_hosts() -> List[Dict[str, Any]]:
    # Solo devuelve la lista de servidores que vamos a vigilar
    return CONF.get("hosts", [])

def obtener_timeout() -> float:
    # Devuelve cuanto tiempo maximo vamos a esperar a que un puerto responda
    return CONF.get("timeout", 2.0)