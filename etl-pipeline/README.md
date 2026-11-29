# etl-pipeline

Pipeline ETL que transforma los datos abiertos del Cabildo en los GeoJSON que
alimentan la API, el dashboard y la app móvil.

```text
run_pipeline.py            # Entrada: python etl-pipeline/run_pipeline.py
etl/
├── config.py              # Rutas de entrada, salida y destinos de replicación
├── domain/                # Reglas puras sobre GeoDataFrames en memoria
│   ├── construccion_grid.py       # Malla hexagonal de 500 m ajustada a la isla
│   ├── diccionario_actividades.py # Excel de reglas → configuración de actividades
│   ├── unificacion_puntos.py      # Unión de capas y proyección a EPSG:32628
│   ├── conteo_hexagonos.py        # Cruce espacial y pivotado q_*
│   ├── saturacion.py              # min(conteo, límite) por actividad
│   └── suavizado_espacial.py      # Kernel por anillos (1.0 / 0.5 / 0.25)
├── ports/lectura.py       # LectorGeoJSON, EscritorGeoJSON, LectorReglas
└── adapters/              # geojson.py, reglas_excel.py
tests/                     # 27 tests, incluye integración con fixtures
docs/                      # Fase histórica en R (modelado_data.Rmd) que genera data-clean/
resources/                 # Excel de reglas de negocio
```

## Flujo

```mermaid
flowchart LR
    A[data-raw] -->|R (docs/modelado_data.Rmd)| B[data-clean]
    B --> C[grid hexagonal]
    C --> D[tabla maestra q_*]
    E[resources/*.xlsx] --> F[diccionario de actividades]
    F --> D --> G[saturación sat_*]
    G --> H[suavizado]
    H --> I[data-processed]
    I -->|replicación| J[backend/data]
    I -->|replicación| K[streamlit-app/data]
    I -->|replicación| L[mobile/assets/data]
```

## Ejecución

```bash
python scripts/descargar_datos.py     # descarga data-raw, data-clean y resources
pip install -r etl-pipeline/requirements.txt
python etl-pipeline/run_pipeline.py
```

Las salidas se generan en `etl-pipeline/data-processed/` y se replican a las
carpetas de datos de cada aplicación (sin duplicarlas en el repositorio).

## Tests

```bash
pytest etl-pipeline/tests
```
