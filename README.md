# Telemetría de F1: Gran Premio de Bélgica 2026

Obligatorio Big Data. Pipeline de datos con la telemetría del fin de semana completo en Spa-Francorchamps (prácticas, clasificación y carrera): de los datos crudos a un modelo en estrella en Parquet, y de ahí a 8 preguntas y un dashboard.

## Contenido

| Archivo | Qué hace |
|---|---|
| `init.py` | Descarga los datos con FastF1 y escribe los archivos crudos en `lnd/` |
| `01_lnd_to_rfn.ipynb` | Notebook 1: perfila, limpia y modela `lnd/` y escribe el modelo en estrella (Parquet) en `rfn/` |
| `02_preguntas_y_visualizaciones.ipynb` | Notebook 2: responde las 8 preguntas con `rfn/` y genera las tablas del dashboard en `rfn/agg/` |
| `requirements.txt` | Librerías necesarias |

## Cómo ejecutarlo

Todos los comandos se ejecutan **desde esta carpeta**, porque las rutas (`lnd/`, `rfn/`) son relativas.

1. Instalar las librerías (probado con Python 3.14.7):
   ```
   pip install -r requirements.txt
   ```
2. Obtener los datos crudos en `lnd/` (ver la sección siguiente).
3. Ejecutar el **Notebook 1** completo con "Reiniciar y ejecutar todo". No ejecutar celdas sueltas ni dos veces: la conversión de tiempos no se puede repetir y las aserciones detienen la ejecución si pasa.
4. Ejecutar el **Notebook 2** completo, después del 1.

Resultado: `rfn/` con 5 tablas en Parquet, `rfn/agg/` con las tablas del dashboard (CSV y un libro de Excel), y `docs/` con el diagrama del modelo y las definiciones de Hive.

## Los datos no están en el repositorio

GitHub no acepta archivos de más de 100 MB, y los datos pesan mucho más:

| Carpeta | Tamaño aproximado |
|---|---|
| `lnd/` (datos crudos) | 1,2 GB (`telemetry_full_race.json` solo) |
| `rfn/` (modelo refinado) | 136 MB (`fact_telemetry.parquet` solo, 134 MB) |

Se regeneran así:
- **`init.py`** descarga todo desde la fuente. Desde octubre de 2026, Formula 1 exige iniciar sesión para acceder a sus datos de tiempos, y FastF1 (3.9.0 o posterior) lo resuelve con una cuenta **F1TV Access o superior (de pago)**. Credenciales: variables de entorno `F1_USERNAME` y `F1_PASSWORD`, o se piden por consola.
- **Alternativa sin cuenta:** descargar `lnd/` ya generada desde el enlace indicado abajo, descomprimirla en esta carpeta y seguir desde el paso 3.

Enlace a `lnd/`: https://drive.google.com/drive/folders/1r43gTr0gHdFq87lo0Z6-wtS0QfkS9CS2?usp=sharing

## Dashboard

Publicado en Tableau Public: https://public.tableau.com/app/profile/gonzalo.perez.ramos/viz/F1_data_analyisis/F1GPBlgica2026
