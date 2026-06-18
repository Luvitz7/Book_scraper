# Book scraper

Proyecto en Python para extraer libros desde [Books to Scrape](https://books.toscrape.com/) y exportar la informacion a un archivo CSV.

## Que hace

- Obtiene las categorias de la tienda.
- Recorre las paginas de cada categoria.
- Extrae titulo, precio, rating y URL de cada libro.
- Guarda todo en `books.csv`.

## Requisitos

- Python 3.9 o superior.
- Las dependencias de Python:
  - `requests`
  - `beautifulsoup4`

## Instalacion

Instala las dependencias con:

```bash
pip install requests beautifulsoup4
```

## Uso

Ejecuta el script principal:

```bash
python app.py
```

Al finalizar, se genera o sobrescribe el archivo `books.csv` en la raiz del proyecto.

## Estructura de salida

El CSV incluye estas columnas:

- `Theme`
- `Title`
- `Price`
- `Rating`
- `Url`

## Notas

- El script depende de la disponibilidad de `books.toscrape.com`.
- Si la pagina cambia su estructura HTML, el scraping puede dejar de funcionar.
- El archivo `books.csv` incluido en el proyecto es un ejemplo de salida generada.

