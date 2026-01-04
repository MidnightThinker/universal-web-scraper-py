import requests
from bs4 import BeautifulSoup
import time
import random
from urllib.parse import urljoin

# Configuración de Headers para simular un navegador real
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

def obtener_sopa(url):
    """
    Realiza una petición HTTP GET a la URL y devuelve un objeto BeautifulSoup.
    Maneja errores de conexión básicos.
    """
    try:
        print(f"Conectando a: {url}")
        respuesta = requests.get(url, headers=HEADERS, timeout=10)
        respuesta.raise_for_status() # Lanza error si no es 200 OK
        return BeautifulSoup(respuesta.text, 'html.parser')
    except requests.exceptions.RequestException as e:
        print(f"Error al conectar con {url}: {e}")
        return None

def extraer_items_pagina(soup):
    """
    Extrae la información de los libros de una página específica.
    Adaptado para: http://books.toscrape.com/
    Devuelve una lista de diccionarios.
    """
    items = []
    # En books.toscrape.com, cada libro está en un <article class="product_pod">
    libros = soup.find_all('article', class_='product_pod')

    for libro in libros:
        # Título
        h3 = libro.find('h3')
        titulo = h3.find('a')['title'] if h3 else "Sin título"
        
        # Precio
        precio_div = libro.find('div', class_='product_price')
        precio = precio_div.find('p', class_='price_color').text if precio_div else "N/A"
        
        # Disponibilidad (Opcional, pero buen detalle)
        stock = libro.find('p', class_='instock availability')
        disponible = stock.text.strip() if stock else "Desconocido"

        items.append({
            'titulo': titulo,
            'precio': precio,
            'disponibilidad': disponible
        })
    
    print(f"   Se encontraron {len(items)} items en esta pagina.")
    return items

def obtener_siguiente_pagina(soup, url_actual):
    """
    Busca el enlace a la siguiente página en la paginación.
    Devuelve la URL completa de la siguiente página o None si no existe.
    """
    # En books.toscrape.com el botón next es: <li class="next"><a href="...">next</a></li>
    boton_next = soup.find('li', class_='next')
    if boton_next:
        enlace_relativo = boton_next.find('a')['href']
        # urljoin construye la URL absoluta correctamente
        return urljoin(url_actual, enlace_relativo)
    return None

def ejecutar_scraper(url_inicio, max_paginas=5):
    """
    Función principal que orquesta la navegación por páginas.
    """
    resultados_totales = []
    url_actual = url_inicio
    paginas_visitadas = 0

    while url_actual and paginas_visitadas < max_paginas:
        paginas_visitadas += 1
        print(f"\n--- Procesando Pagina {paginas_visitadas} ---")
        
        soup = obtener_sopa(url_actual)
        if not soup:
            break # Detener si hay error de carga

        # 1. Extraer datos
        nuevos_items = extraer_items_pagina(soup)
        resultados_totales.extend(nuevos_items)

        # 2. Buscar siguiente página
        siguiente_url = obtener_siguiente_pagina(soup, url_actual)
        
        if siguiente_url:
            url_actual = siguiente_url
            # Pausa aleatoria para evitar bloqueos (Robustezt)
            tiempo_espera = random.uniform(1, 3) 
            print(f"Esperando {tiempo_espera:.2f} segundos antes de la siguiente pagina...")
            time.sleep(tiempo_espera)
        else:
            print("No hay mas paginas. Fin del scraping.")
            break
            
    return resultados_totales
