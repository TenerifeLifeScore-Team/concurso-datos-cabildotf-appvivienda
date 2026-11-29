# streamlit-app

Dashboard interno de **validación del modelo** (no es la app pública). Permite mover
sliders y filtros, ver el mapa de calor de la isla con PyDeck y analizar una dirección
o coordenada concretas.

## Estructura

```text
main.py                    # Entrada: streamlit run streamlit-app/main.py
dashboard/
├── inicio.py              # Configuración de página, navegación y despacho de vistas
├── datos.py               # Rutas y cargas cacheadas (st.cache_resource)
├── logic/                 # Lógica pura: preferencias y parseo de coordenadas
├── ports/geocodificador.py
└── adapters/
    ├── geocodificacion/geocodificador_nominatim.py
    └── presentation/       # barra_lateral, vista_mapa_calor, vista_zona_especifica
tests/                     # 34 tests, incluye AppTest de la aplicación completa
```

Reutiliza `lifescore-core` para configuración, cálculo y puntuación.

## Ejecución

```bash
# desde la raíz del repo, con los datos descargados en streamlit-app/data/
pip install -e "packages/lifescore-core[geo]"
pip install -r streamlit-app/requirements.txt
streamlit run streamlit-app/main.py
```

## Tests

```bash
pytest streamlit-app/tests
```

Los tests de AppTest cargan la aplicación con datos de ejemplo en un directorio
temporal: no requieren red ni datos reales.
