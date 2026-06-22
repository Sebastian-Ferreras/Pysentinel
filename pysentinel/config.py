import json
import os

# Variable global para guardar la configuracion
CONF = {}

def cargar_configuracion():
    global CONF
    try:
        # Abrimos el json
        f = open('config.json', 'r')
        datos = f.read()
        CONF = json.loads(datos)
        f.close()
    except Exception as e:
        print("Hubo un error cargando la configuración:", e)
        # Config por defecto si falla
        CONF = {"hosts": [], "timeout": 1}

def obtener_hosts():
    return CONF.get("hosts", [])

def obtener_timeout():
    return CONF.get("timeout", 2.0)