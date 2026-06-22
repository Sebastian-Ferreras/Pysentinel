import time
from typing import List, Dict, Any
import network
import config
import data
import logger

def ejecutar_monitorizacion() -> None:
    # Este es el corazon del programa. Recorre todos los servidores de la configuracion
    # y los revisa uno por uno para ver si estan vivos o muertos.
    print("Arrancando los chequeos...")
    inicio_total = time.time()
    
    lista: List[Dict[str, Any]] = config.obtener_hosts()
    timeout: float = config.obtener_timeout()
    
    for host_info in lista:
        dominio: str = host_info["domain"]
        print("=============================")
        print(f"Poniendo la lupa en: {dominio}")
        
        # Primero tratamos de conseguir la IP real
        ip = network.resolver_dns(dominio)
        
        if ip:
            print(f" -> Genial, el DNS nos dio la IP: {ip}")
            logger.registrar(f"DNS funciona para {dominio}")
            
            data.estado_actual[dominio] = {"ip": ip, "puertos": {}}
            
            # Ahora recorremos todos los puertos que queremos vigilar en este host
            for puerto in host_info["ports"]:
                print(f" -> Toco la puerta {puerto} ...")
                abierto, ms = network.chequear_puerto(dominio, puerto, timeout)
                
                if abierto:
                    print(f"    [ABIERTO] Respondio en: {round(ms, 2)} ms")
                    data.estado_actual[dominio]["puertos"][str(puerto)] = "ABIERTO"
                    data.historico.append(f"El puerto {puerto} de {dominio} esta abierto y recibiendo visitas.")
                else:
                    print("    [CERRADO] Nadie abrio la puerta.")
                    data.estado_actual[dominio]["puertos"][str(puerto)] = "CERRADO"
                    logger.registrar(f"Fallo al conectar al puerto {puerto} en {dominio}", "ERROR")
                    data.historico.append(f"PROBLEMA: Puerto {puerto} cerrado en {dominio}")
        else:
            # Si falla el DNS, damos por caido todo el servidor de una vez
            print(f" -> Uff, error de DNS. No encuentro a {dominio}")
            logger.registrar(f"Fallo el DNS para {dominio}", "ERROR")
            data.estado_actual[dominio] = "CAIDO"
            data.historico.append(f"PROBLEMA: El servidor {dominio} no aparece (falla DNS)")
            
    fin_total = time.time()
    print("=============================")
    print(f"Listo, terminamos de revisar todo en {round(fin_total - inicio_total, 2)} segundos.")