# Proyecto 2: Web Scraper Versátil con Paginación 🕷️

Este es un sistema profesional de Web Scraping diseñado para navegar automáticamente por múltiples páginas de un sitio web, extraer información estructurada y guardarla de forma ordenada.

## 📋 Características

- **Paginación Automática**: Detecta y navega por el botón "Siguiente" o itera URLs.
- **Evasión de Bloqueos**: Implementa `User-Agent` y pausas aleatorias (`time.sleep`) para simular comportamiento humano.
- **Modularidad**: Código organizado en módulos (`src/`) para fácil mantenimiento.
- **Gestión Automática de Archivos**: La carpeta `data/` se crea automáticamente si no existe.

## 📁 Estructura del Proyecto

```plaintext
proyecto-web-scraper/
├── data/               # Aquí aparecerán los archivos CSV (Generado automáticamente)
├── src/
│   ├── __init__.py
│   ├── scraper.py      # Lógica de extracción y navegación
│   └── utils.py        # Gestión de archivos y directorios
├── main.py             # Punto de entrada
├── requirements.txt    # Dependencias
└── README.md           # Esta guía
```

## 🚀 Instalación y Uso

1.  **Instalar Dependencias**
    Asegúrate de tener Python instalado. Ejecuta en tu terminal:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Ejecutar el Scraper**
    Desde la carpeta raíz del proyecto (`proyecto-web-scraper`), corre:
    ```bash
    python main.py
    ```

3.  **Ver Resultados**
    Revisa la carpeta `data/`. Encontrarás un archivo `resultados_finales.csv` con los datos extraídos.

## 🛠️ Personalización

- **Cambiar Objetivo**: Edita `URL_SEMILLA` en `main.py`.
- **Ajustar Datos**: Modifica la función `extraer_items_pagina` en `src/scraper.py` para adaptar los selectores CSS a tu web objetivo.
- **Límites**: Cambia `MAX_PAGINAS` en `main.py` para controlar cuánto scrapear.

---
Generado siguiendo estrictas prácticas de Ingeniería de Software.
