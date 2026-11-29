# lifescore-core

Núcleo de dominio de Tenerife LifeScore con **arquitectura hexagonal**. Es el paquete
Python compartido por `backend/`, `streamlit-app/` y `etl-pipeline/`.

```text
src/lifescore_core/
├── domain/          # Nunca importa infraestructura externa (solo numpy)
│   ├── models/      # ActividadConfig, PreferenciasUsuario, TablaHexagonos, resultados
│   ├── scoring/     # agregación por grupos, prima de proximidad, paleta de colores
│   └── constantes.py
├── ports/           # Interfaces (Protocol) que implementan los adaptadores
│   ├── repositorio_hexagonos.py
│   ├── repositorio_puntos_interes.py
│   └── proveedor_resumen_ia.py
├── application/     # Casos de uso
│   ├── calcular_mapa_calor.py
│   ├── analizar_punto.py
│   ├── obtener_configuracion_ui.py
│   └── redactar_resumen_zona.py
└── adapters/geojson/   # Adaptadores de carga GeoJSON (implementan los puertos)
```

Reglas de la arquitectura:

- `domain/` no importa de `ports/`, `application/` ni `adapters/`.
- `application/` importa `domain/` y `ports/`, nunca adaptadores concretos.
- Los adaptadores implementan los puertos; quién los construye es la aplicación
  (raíz de composición).

Instalación y tests:

```bash
pip install -e "packages/lifescore-core[geo]"
pytest packages/lifescore-core/tests
```
