from pathlib import Path


def explorarRuta(ruta, carpetas_ignoradas, archivo_salida, prefijo=""):
    """
    Función recursiva para explorar una ruta y escribir su estructura
    en un archivo de salida.
    """
    try:
        # Itera sobre los elementos del directorio
        for item in ruta.iterdir():
            # Filtra archivos ocultos (.), especiales (_) o en la lista de ignorados
            if not item.name.startswith('.') and \
                    not item.name.startswith('_') and \
                    item.name not in carpetas_ignoradas:

                if item.is_dir():
                    # Si es un directorio, lo escribe y vuelve a llamar a la función
                    archivo_salida.write(f"{prefijo}[{item.name}]\n")
                    explorarRuta(item, carpetas_ignoradas, archivo_salida, prefijo + "   ")

                else:
                    # Si es un archivo, solo lo escribe
                    archivo_salida.write(f"{prefijo}- {item.name}\n")

    # Manejo de errores básicos durante la exploración
    except PermissionError:
        archivo_salida.write(f"{prefijo}¡Error de permisos en {item.name}!\n")
    except FileNotFoundError:
        archivo_salida.write(f"{prefijo}¡Error, no se encontró {item.name}!\n")
    except Exception as e:
        archivo_salida.write(f"{prefijo}Error inesperado en {item.name}: {e}\n")


# --- Código Principal (Configuración) ---

# 1. Obtener ruta de inicio
puntoPartida = input("Ingrese el nombre del punto de partida: ")
rutaObtenida = Path(puntoPartida)

# 2. Obtener carpetas ignoradas
carpetasIgnoradas = list()
pregunta = input("Desea ingresar una carpeta a ignorar? SI/NO: ")

# Bucle para añadir múltiples carpetas a ignorar
while pregunta.lower() == "si":
    carpetaIgnorada = input("Ingrese el nombre de la carpeta de ignoradas: ")
    carpetasIgnoradas.append(carpetaIgnorada)
    pregunta = input("Desea ingresar otra carpeta a ignorar? SI/NO: ")

# 3. Obtener ruta de destino para el TXT
ruta_destino_str = input("Ingrese la ruta completa para guardar el archivo (ej: /home/tomas/mapa.txt): ")
ruta_destino = Path(ruta_destino_str)

# --- Ejecución ---

# Verifica si la ruta de inicio es un directorio válido
if rutaObtenida.is_dir():

    # Usamos 'try...except' para manejar errores al escribir el archivo
    try:
        # 'with open' abre el archivo y se encarga de cerrarlo automáticamente
        with open(ruta_destino, 'w', encoding='utf-8') as f:
            print(f"Explorando: {rutaObtenida}...")

            # Escribe un encabezado en el archivo de salida
            f.write(f"Mapa del directorio: {rutaObtenida}\n")
            f.write("-" * 40 + "\n")

            # Llama a la función recursiva para iniciar el proceso
            explorarRuta(rutaObtenida, carpetasIgnoradas, f, prefijo="")

        print(f"\n¡Éxito! El mapa del directorio se ha guardado en: {ruta_destino}")

    except IOError as e:
        # Informa si hay un error al intentar escribir el archivo (ej. permisos)
        print(f"\nError: No se pudo escribir el archivo en {ruta_destino}")
        print(f"Detalle: {e}")

else:
    # Informa si la ruta de inicio no existe o no es un directorio
    print(f"Error: La ruta '{puntoPartida}' no existe o no es un directorio.")