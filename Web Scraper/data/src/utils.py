import os
import csv
import json

def verificar_directorio_data():
    """
    Verifica si el directorio 'data/' existe en la raíz del proyecto.
    Si no existe, lo crea automáticamente.
    """
    ruta_data = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
    if not os.path.exists(ruta_data):
        print(f"Info: La carpeta 'data/' no existia. Creandola en: {ruta_data}")
        os.makedirs(ruta_data)
    else:
        print(f"Info: Carpeta 'data/' detectada correctamente.")
    return ruta_data

def guardar_csv(datos, nombre_archivo):
    """
    Guarda una lista de diccionarios en un archivo CSV dentro de la carpeta data/.
    
    Args:
        datos (list): Lista de diccionarios con la información recolectada.
        nombre_archivo (str): Nombre del archivo (ej: 'resultados.csv').
    """
    if not datos:
        print("Atencion: No hay datos para guardar.")
        return

    ruta_data = verificar_directorio_data()
    ruta_completa = os.path.join(ruta_data, nombre_archivo)
    
    # Obtener encabezados del primer diccionario
    encabezados = datos[0].keys()

    try:
        with open(ruta_completa, mode='w', newline='', encoding='utf-8') as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=encabezados)
            escritor.writeheader()
            escritor.writerows(datos)
        print(f"Exito: Datos guardados en '{ruta_completa}' ({len(datos)} registros).")
    except Exception as e:
        print(f"Error al guardar CSV: {e}")
