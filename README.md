# Tenerife LifeScore

Solución de **datos abiertos + IA** para ayudar a elegir zona de residencia en Tenerife.
Puntúa cada zona de la isla de 0 a 10 según los servicios cercanos, ponderados por las
preferencias del usuario, y genera un resumen textual con un LLM.

Desarrollada por 3 personas. **Primer premio del II Concurso de Datos Abiertos del
Cabildo de Tenerife (2026).**

## Arquitectura

```mermaid
flowchart TB
    subgraph datos["Datos Abiertos (release assets)"]
        RAW["data-raw (9 GeoJSON)"]
        LIMPIO["data-clean (7 capas)"]
    end

    subgraph etl["etl-pipeline (Python hexagonal)"]
        ETL["etl/aplicacion/pipeline.py<br/>grid → diccionario → puntos<br/>→ tabla maestra → saturación → suavizado"]
    end

    subgraph nucleo["packages/lifescore-core (dominio compartido)"]
        DOM["domain: modelos + scoring<br/>ports + application + adapters/geojson"]
    end

    subgraph backend["backend (FastAPI)"]
        API["app/main.py<br/>/config /calculate<br/>/calculate-point /explain-point"]
        GROQ["adaptador Groq (perezoso)"]
    end

    subgraph streamlit["streamlit-app (validación)"]
        ST["dashboard/ (vistas + lógica)"]
    end

    subgraph movil["mobile (Flutter)"]
        APP["core/domain · core/ports · core/adapters<br/>features/{home, explore, my_zone, settings, onboarding, shared}"]
    end

    RAW --> ETL
    LIMPIO --> ETL
    ETL -->|"copia automática"| DATOS[("backend/data ·<br/>streamlit-app/data ·<br/>mobile/assets/data")]
    ETL --> DOM
    DATOS --> API
    DATOS --> ST
    DATOS --> APP
    DOM --> API
    DOM --> ST
    API -->|"HTTPS"| APP
    GROQ --> API
```

| Pieza | Tecnología | Función |
|---|---|---|
| `packages/lifescore-core/` | Python | Núcleo de dominio hexagonal compartido por backend, streamlit y ETL |
| `backend/` | FastAPI + Groq | API de puntuación y resúmenes con IA |
| `streamlit-app/` | Streamlit + PyDeck | Dashboard interno de validación del modelo |
| `etl-pipeline/` | Python + GeoPandas | Limpieza, grid hexagonal, saturación y suavizado |
| `mobile/` | Flutter | App Android/iOS con mapa de calor, perfiles y análisis IA |
| `scripts/` | Python | Descarga de datos desde las releases |

## Modelo de puntuación

- **129 actividades** agrupadas en **19 sliders** y **4 macro-categorías** (peso y límite
  por actividad, definidos en `etl-pipeline/resources/Tipos de actividades - TenerifeLifeScore.xlsx`).
- Cada hexágono de ~500 m recibe `sat = min(conteo, límite)` por actividad (ley de
  rendimientos decrecientes) y un suavizado por anillos vecinos (1.0 / 0.5 / 0.25).
- Score de grupo = 10 · Σ(valor·peso) / Σ(límite·peso); score final = media ponderada
  de grupos según los sliders del usuario. Desmarcar una actividad la elimina del
  numerador y del denominador.
- `/calculate` usa los hexágonos precalculados y suavizados por el ETL;
  `/calculate-point` calcula en vivo un radar sobre los 23.414 POI con prima de
  proximidad por distancia (≤150 m → 1.2 … >5 km → 0). **No son matemáticamente
  idénticos por diseño**: comparten la fórmula de agregación, pero obtienen el conteo
  por caminos distintos.

## Puesta en marcha

```bash
git clone <repo> && cd <repo>

# 1. Datos de ejecución (desde los assets de la última release)
python scripts/descargar_datos.py            # o --version vX.Y.Z, --force

# 2. Núcleo compartido
pip install -e "packages/lifescore-core[geo]"

# 3. API
pip install -r backend/requirements.txt
uvicorn backend.app.main:app --reload         # desde la raíz del repo

# 4. Dashboard de validación (opcional)
pip install -r streamlit-app/requirements.txt
streamlit run streamlit-app/main.py

# 5. ETL (opcional; requiere etl-pipeline/data-clean/)
pip install -r etl-pipeline/requirements.txt
python etl-pipeline/run_pipeline.py

# 6. App móvil
cd mobile && flutter pub get
flutter run --dart-define=CARTO_API_KEY=<clave>
```

### Variables de entorno

| Variable | Pieza | Descripción |
|---|---|---|
| `GROQ_API_KEY` | backend | Clave de Groq. Sin ella la API arranca igual y `/explain-point` devuelve un mensaje de reserva. |
| `MODELO_RESUMEN_IA` | backend | Modelo de Groq (por defecto `openai/gpt-oss-120b`). |
| `ORIGENES_CORS` | backend | Orígenes permitidos, separados por comas (por defecto `*`). |
| `DIRECTORIO_DATOS` | backend / streamlit | Directorio alternativo de datos de ejecución. |
| `LIFESCORE_API_URL` | mobile | URL de la API (`--dart-define`). |
| `CARTO_API_KEY` | mobile | Clave de tiles CARTO (`--dart-define`); ya no vive en el código. |

## Datos y versiones

- **El repositorio no versiona datos ni binarios.** Todo se obtiene con
  `scripts/descargar_datos.py` desde los *assets* de las releases.
- Los assets por release son: `datos-crudos.tar.gz`, `datos-limpios.tar.gz`,
  `datos-procesados-etl.tar.gz`, `datos-backend.tar.gz`, `grid-movil.geojson`,
  `TenerifeLifeScore.apk` y `TenerifeLifeScore.ipa`.
- **Versionado**: semver puro `vMAJOR.MINOR.PATCH` en los nombres de release, sin
  palabras descriptivas (la descripción va en las notas de la release).
  `feat` → minor · `fix` · patch · cambio incompatible → major.

## Metodología

Gitflow sobre GitHub: `dev` (develop) es la rama de integración; cada trabajo sale de
`dev` como `refactor/*`, `feat/*`, etc., con **commits atómicos** y mensajes breves en
imperativo con prefijo convencional (`feat:`, `fix:`, `refactor:`, `test:`, `chore:`,
`docs:`, `ci:`, `style:`).

## Calidad

- Python: **ruff** (lint + formato, PEP 8) y **pytest** con cobertura mínima del 75 %
  (`pyproject.toml`). Suite actual: 146 tests, ~95 % de cobertura.
- Dart: **very_good_analysis**, `dart format`, `flutter test`. Suite actual: 78 tests,
  ~90 % de cobertura.
- CI en `.github/workflows/ci.yml` ejecuta lint, formato y tests de ambos lenguajes
  en cada PR a `main` o `dev`.
