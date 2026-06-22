import json
from pathlib import Path
import data
import datetime
import logging

# Usamos Path que es mucho mas seguro y moderno para manejar carpetas
REPORTS_DIR = Path("reports")

def crear_carpetas() -> None:
    # Se asegura de que la carpeta de reportes exista antes de intentar guardar algo ahi
    if not REPORTS_DIR.exists():
        REPORTS_DIR.mkdir()

def generar_json() -> None:
    # Agarra todo lo que tenemos en la memoria y lo tira en un archivo JSON ordenadito
    crear_carpetas()
    archivo_json = REPORTS_DIR / "resumen.json"
    try:
        with open(archivo_json, "w", encoding='utf-8') as f:
            json.dump(data.estado_actual, f, indent=4)
        print(f"Reporte listo y guardado en {archivo_json}")
    except Exception as e:
        print(f"Paso algo malo al crear el json: {e}")
        logging.error(f"Error generando reporte JSON: {e}")

def generar_txt() -> None:
    # Hace lo mismo que el JSON pero en un formato amigable para que lo lea una persona
    crear_carpetas()
    archivo_txt = REPORTS_DIR / "resumen.txt"
    try:
        with open(archivo_txt, "w", encoding='utf-8') as f:
            f.write("=== REPORTE DE INFRAESTRUCTURA PYSENTINEL ===\n")
            f.write("Fecha: " + str(datetime.datetime.now()) + "\n\n")
            
            for clave, valor in data.estado_actual.items():
                f.write("HOST: " + clave + "\n")
                if valor == "CAIDO":
                    f.write("ESTADO GENERAL: CAIDO / OFFLINE\n")
                else:
                    f.write("IP: " + valor["ip"] + "\n")
                    for p_clave, p_valor in valor["puertos"].items():
                        f.write("  - Puerto " + p_clave + ": " + p_valor + "\n")
                f.write("\n")
        print(f"Reporte listo y guardado en {archivo_txt}")
    except Exception as e:
        print(f"Paso algo malo al crear el txt: {e}")
        logging.error(f"Error generando reporte TXT: {e}")