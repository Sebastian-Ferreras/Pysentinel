import sys
import config
import monitor
import reports
import data
import logger

def mostrar_menu() -> None:
    # Solo pinta las opciones bonitas en la pantalla de la terminal
    print("\n" + "*" * 30)
    print("      PySentinel CLI v1.1")
    print("*" * 30)
    print("1. Mostrar servidores a vigilar")
    print("2. Poner en marcha el monitor")
    print("3. Ver como esta todo ahora mismo")
    print("4. Sacar reportes (JSON y TXT)")
    print("5. Ver todo lo que ha pasado hoy")
    print("6. Salir")

def main() -> None:
    # Punto de entrada. Aqui arranca y mantenemos el programa vivo en un bucle
    config.cargar_configuracion()
    logger.registrar("Arranco el PySentinel, todo listo")
    
    while True:
        mostrar_menu()
        opc = input("\nQue quieres hacer?: ")
        
        if opc == "1":
            # Mostramos lo que leimos del JSON de configuracion
            lista = config.obtener_hosts()
            print("\n--- Servidores Configurados ---")
            for item in lista:
                print(f"Dominio: {item['domain']} | Puertos: {item['ports']}")
        
        elif opc == "2":
            # Llamamos al motor principal que hace los chequeos de red
            monitor.ejecutar_monitorizacion()
            
        elif opc == "3":
            # Imprimimos lo que tenemos guardado en memoria RAM
            print("\n--- Estado General ---")
            if not data.estado_actual:
                print("Todavia no hay datos. Tienes que correr la opcion 2 primero.")
            else:
                for k, v in data.estado_actual.items():
                    print(f"Destino: {k} -> {v}")
                    
        elif opc == "4":
            # Escribimos los archivos fisicos en la carpeta de reportes
            if not data.estado_actual:
                print("\nPrimero pon a correr el monitor (opcion 2) antes de sacar reportes.")
            else:
                reports.generar_json()
                reports.generar_txt()
                
        elif opc == "5":
            # Mostramos el registro de eventos que llevamos en la memoria
            print("\n--- Lo que ha pasado hasta ahora ---")
            if not data.historico:
                print("Todo super tranquilo, no hay eventos todavia.")
            else:
                for ev in data.historico:
                    print(f"- {ev}")
                    
        elif opc == "6":
            # Cerramos todo de manera limpia y segura
            print("\nNos vemos, apagando PySentinel...")
            logger.registrar("El usuario cerro la app, adios")
            sys.exit(0)
            
        else:
            print("\nEsa opcion no existe. Escribe un numero del 1 al 6.")

if __name__ == "__main__":
    main()