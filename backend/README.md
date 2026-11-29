# backend

API REST de Tenerife LifeScore (FastAPI). Expone el cálculo de puntuaciones y los
resúmenes de IA sobre los datos GeoJSON cargados en memoria al arrancar.

## Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/` | Estado del servicio |
| GET | `/config` | Jerarquía macro → grupo → items para la UI |
| POST | `/calculate` | Puntuación y color de todos los hexágonos |
| POST | `/calculate-point` | Puntuación instantánea de un punto (radar) + desglose |
| POST | `/explain-point` | Resumen del asesor IA para un punto |

## Estructura

```text
app/
├── main.py                  # crear_app() + lifespan (carga de datos, fail-fast)
├── config.py                # ConfiguracionAplicacion desde variables de entorno
├── esquemas_api.py          # Modelos pydantic de petición y respuesta
├── contexto.py              # Raíz de composición: construye puertos y adaptadores
└── adapters/
    ├── ai/generador_resumen_groq.py      # ProveedorResumenIA vía Groq (perezoso)
    └── presentation/rutas.py             # Endpoints
```

Los repositorios GeoJSON y la fórmula de puntuación viven en `lifescore-core`
(consultar su README).

## Ejecución

```bash
# desde la raíz del repo, con los datos descargados en backend/data/
pip install -e "packages/lifescore-core[geo]"
pip install -r backend/requirements.txt
uvicorn backend.app.main:app --reload
```

Variables: `GROQ_API_KEY`, `MODELO_RESUMEN_IA`, `ORIGENES_CORS`, `DIRECTORIO_DATOS`.
Sin `GROQ_API_KEY` la API arranca igual; `/explain-point` devuelve el mensaje de
reserva. Si faltan datos de ejecución el arranque falla con un mensaje indicando
`python scripts/descargar_datos.py`.

## Tests

```bash
pytest backend/tests
```

Usan datos GeoJSON pequeños generados en `tmp_path` y un proveedor de IA falso:
no requieren red ni datos reales.
