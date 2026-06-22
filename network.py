import socket
import time
import ipaddress
import logging
from typing import Optional, Tuple

def resolver_dns(host: str) -> Optional[str]:
    # Intenta convertir el nombre de dominio (como google.com) en su numero de IP
    try:
        ip = socket.gethostbyname(host)
        return ip
    except socket.gaierror:
        logging.warning(f"No pude resolver el DNS de: {host}")
        return None

def chequear_puerto(host: str, puerto: int, timeout: float = 2.0) -> Tuple[bool, float]:
    # Hace el trabajo sucio de intentar conectarse a un puerto especifico
    # Retorna si tuvo exito y cuanto tiempo le tomo en total
    tiempo_total = 0.0
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            inicio = time.time()
            s.connect((host, puerto))
            fin = time.time()
            tiempo_total = (fin - inicio) * 1000
            return True, tiempo_total
    except (socket.timeout, ConnectionRefusedError):
        # Si tarda mucho o nos rechazan la conexion, asumimos que el puerto esta cerrado
        return False, 0.0
    except OSError as e:
        logging.error(f"Paso algo raro al conectar con {host}:{puerto} -> {e}")
        return False, 0.0

def es_ip_valida(ip_str: str) -> bool:
    # Una validacion rapida para saber si lo que nos pasaron parece una IP real
    try:
        ipaddress.ip_address(ip_str)
        return True
    except ValueError:
        return False