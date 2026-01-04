from src.scraper import ejecutar_scraper
from src.utils import guardar_csv

def main():
    print("Iniciando Web Scraper con Paginacion")
    print("====================================")

    # Configuración
    URL_SEMILLA = "http://books.toscrape.com/"
    MAX_PAGINAS = 3 # Limite seguro para prueba, el usuario puede aumentarlo
    ARCHIVO_SALIDA = "resultados_finales.csv"

    # 1. Ejecutar el scraping
    datos_extraidos = ejecutar_scraper(URL_SEMILLA, MAX_PAGINAS)

    # 2. Guardar resultados
    if datos_extraidos:
        print(f"\nResumen: Se recolectaron {len(datos_extraidos)} libros en total.")
        guardar_csv(datos_extraidos, ARCHIVO_SALIDA)
    else:
        print("\nAtencion: No se obtuvieron datos. Revisa tu conexion o la URL.")

    print("\nProceso finalizado.")

if __name__ == "__main__":
    main()
